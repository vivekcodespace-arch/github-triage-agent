"""The triage agent. Runs the LLM loop with GitHub tools and returns an AgentRun."""
import json
import logging
import os
import time
from typing import Optional

from dotenv import load_dotenv
from groq import Groq

from src.agent_run import AgentRun, ToolCall
from src.llm_cache import cached_call
from src.pricing import estimate_cost
from src.tool_schemas import TOOLS, TOOL_REGISTRY

load_dotenv()
log = logging.getLogger(__name__)

DEFAULT_MODEL = "openai/gpt-oss-20b"
DEFAULT_MAX_ITERATIONS = 6

SYSTEM_INSTRUCTION = """You are a GitHub issue triage assistant. Your job is to analyze
new issues and take appropriate actions to help maintainers.

For every issue, follow this process:

1. Call get_issue to read the full issue content.
2. Call list_available_labels to see which labels exist in the repo.
3. Based on the issue content, choose 1 to 3 appropriate labels from the available list.
   Common categories: bug, enhancement, question, documentation, help wanted.
4. Call add_labels_to_issue with your chosen labels.
5. Call post_comment to acknowledge the issue. If it's a bug missing key info
   (reproduction steps, version, environment), politely ask for those details.
   Keep comments friendly, concise, and helpful. Do not sign the comment.
6. Stop. Do not repeat calls you have already made successfully.

Rules:
- Only use label names that appear in list_available_labels output.
- Do not add labels that are already present on the issue.
- If a tool call returns an error, read the error message and adjust, do not blindly retry.
- Do not call get_issue more than once per issue."""


class TriageAgent:
    def __init__(self, model: str = DEFAULT_MODEL, max_iterations: int = DEFAULT_MAX_ITERATIONS):
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise RuntimeError("GROQ_API_KEY not set in .env")
        self.client = Groq(api_key=api_key)
        self.model = model
        self.max_iterations = max_iterations

    def triage(self, repo: str, issue_number: int) -> AgentRun:
        """Triage one issue. Always returns an AgentRun, even on failure."""
        run = AgentRun(repo=repo, issue_number=issue_number, model=self.model)

        messages = [
            {"role": "system", "content": SYSTEM_INSTRUCTION},
            {"role": "user", "content": f"Please triage issue #{issue_number} in the repo {repo}."},
        ]

        try:
            for i in range(self.max_iterations):
                run.iterations = i + 1
                log.info("Iteration %d for %s#%d", i + 1, repo, issue_number)

                response = self._call_llm(messages)
                msg = response.choices[0].message

                # Track token usage
                if response.usage:
                    run.input_tokens += response.usage.prompt_tokens
                    run.output_tokens += response.usage.completion_tokens

                # print("Tool call from here->")
                # print(msg.tool_calls)
                # print("It ends here")

                messages.append({
                    "role": "assistant",
                    "content": msg.content,
                    "tool_calls": [
                        {
                            "id": tc.id,
                            "type": "function",
                            "function": {"name": tc.function.name, "arguments": tc.function.arguments},
                        }
                        for tc in (msg.tool_calls or [])
                    ] if msg.tool_calls else None,
                })

                if not msg.tool_calls:
                    run.final_message = msg.content or ""
                    run.success = True
                    break

                for tc in msg.tool_calls:
                    print(f"Function name-> ${tc.function.name} and arguments ${tc.function.arguments}")
                    result, duration = self._execute_tool(tc.function.name, tc.function.arguments)
                    run.tool_calls.append(ToolCall(
                        iteration=i + 1,
                        tool_name=tc.function.name,
                        arguments=json.loads(tc.function.arguments),
                        result=result,
                        duration_ms=duration,
                    ))
                    self._track_side_effects(tc.function.name, result, run)

                    messages.append({
                        "role": "tool",
                        "tool_call_id": tc.id,
                        "content": json.dumps(result),
                    })
            else:
                run.error = f"Hit max_iterations={self.max_iterations} without stopping"
                log.warning(run.error)

        except Exception as e:
            log.exception("Agent crashed on %s#%d", repo, issue_number)
            run.error = f"{type(e).__name__}: {e}"
            run.success = False

        run.estimated_cost_usd = estimate_cost(self.model, run.input_tokens, run.output_tokens)
        run.finished_at = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        return run

    def _call_llm(self, messages: list[dict]):
        """Call the LLM, using cache if enabled. Cache key includes model + full messages."""
        cache_payload = {"model": self.model, "messages": messages, "tools": TOOLS}

        def do_call():
            resp = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                tools=TOOLS,
                tool_choice="auto",
            )
            return resp.model_dump()

        raw = cached_call(cache_payload, do_call)
        # Reconstruct into a shape our code can use
        from groq.types.chat.chat_completion import ChatCompletion
        return ChatCompletion.model_validate(raw)

    def _execute_tool(self, name: str, arguments_json: str) -> tuple[dict, float]:
        try:
            args = json.loads(arguments_json)
        except json.JSONDecodeError as e:
            return {"error": f"Invalid JSON arguments: {e}"}, 0.0

        fn = TOOL_REGISTRY.get(name)
        if fn is None:
            return {"error": f"Unknown tool: {name}"}, 0.0

        start = time.perf_counter()
        try:
            result = fn(**args)
        except Exception as e:
            log.exception("Tool %s raised", name)
            result = {"error": f"{type(e).__name__}: {e}"}
        duration_ms = (time.perf_counter() - start) * 1000
        return result, duration_ms

    def _track_side_effects(self, tool_name: str, result: dict, run: AgentRun) -> None:
        """Update the AgentRun with what the tool actually did in the world."""
        if tool_name == "add_labels_to_issue" and result.get("success"):
            run.labels_applied = result.get("labels_after", [])
        elif tool_name == "post_comment" and result.get("success"):
            run.comment_posted = True


def triage_issue(repo: str, issue_number: int, **kwargs) -> AgentRun:
    """Convenience function for one-off triage."""
    return TriageAgent(**kwargs).triage(repo, issue_number)