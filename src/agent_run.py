"""Data structures for recording an agent's execution."""
from dataclasses import dataclass, field, asdict
from datetime import datetime
from typing import Any


@dataclass
class ToolCall:
    """One tool call the agent made."""
    iteration: int
    tool_name: str
    arguments: dict[str, Any]
    result: dict[str, Any]
    duration_ms: float


@dataclass
class AgentRun:
    """Complete record of one agent execution on one issue."""
    repo: str
    issue_number: int
    model: str
    started_at: str = field(default_factory=lambda: datetime.utcnow().isoformat())
    finished_at: str = ""
    iterations: int = 0
    tool_calls: list[ToolCall] = field(default_factory=list)
    final_message: str = ""
    labels_applied: list[str] = field(default_factory=list)
    comment_posted: bool = False
    input_tokens: int = 0
    output_tokens: int = 0
    estimated_cost_usd: float = 0.0
    success: bool = False
    error: str = ""

    def to_dict(self) -> dict:
        d = asdict(self)
        d["tool_calls"] = [asdict(tc) for tc in self.tool_calls]
        return d