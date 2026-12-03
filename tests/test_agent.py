"""Integration tests for the triage agent.

These hit real APIs (GitHub + Groq). Slow but real. Run with `pytest -m integration`.
Skip during regular development, run before commits.
"""
import os
import pytest
from dotenv import load_dotenv
from src.agent import triage_issue

load_dotenv()

SANDBOX = os.getenv("SANDBOX_REPO")


@pytest.mark.integration
def test_triage_produces_agent_run():
    if not SANDBOX:
        pytest.skip("SANDBOX_REPO not set")
    run = triage_issue(SANDBOX, 1)
    assert run.iterations > 0
    assert run.repo == SANDBOX
    assert run.issue_number == 1
    # It should have called at least get_issue
    tool_names = [tc.tool_name for tc in run.tool_calls]
    assert "get_issue" in tool_names


@pytest.mark.integration
def test_triage_records_cost():
    if not SANDBOX:
        pytest.skip("SANDBOX_REPO not set")
    run = triage_issue(SANDBOX, 1)
    assert run.input_tokens > 0
    assert run.output_tokens > 0
    assert run.estimated_cost_usd > 0