"""Web UI for the GitHub triage agent.

Serves a single page and streams `triage.py` output to it line by line over SSE.
Run from the repo root:   python server.py
Then open http://127.0.0.1:8000
"""
import asyncio
import json
import os
import re
import sys
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI, Query
from fastapi.responses import FileResponse, StreamingResponse

load_dotenv()

ROOT = Path(__file__).resolve().parent
STATIC = ROOT / "static"

# Where the project's own packages live, so `from src.agent import ...` resolves
# and `logs/runs` is written in the usual place. triage.py may sit elsewhere.
PROJECT_ROOT = ROOT

SEARCH_DIRS = [".", "scripts", "bin", "cli", "src", "app"]


def find_triage_script() -> Path | None:
    """Locate triage.py: explicit env var, then the usual places, then a shallow scan."""
    override = os.getenv("TRIAGE_SCRIPT")
    if override:
        candidate = Path(override).expanduser()
        if not candidate.is_absolute():
            candidate = PROJECT_ROOT / candidate
        return candidate if candidate.is_file() else None

    for folder in SEARCH_DIRS:
        candidate = PROJECT_ROOT / folder / "triage.py"
        if candidate.is_file():
            return candidate

    for candidate in sorted(PROJECT_ROOT.glob("*/*/triage.py")):
        if ".venv" not in candidate.parts and "site-packages" not in candidate.parts:
            return candidate
    return None


def nearby_scripts() -> list[str]:
    """Top-level .py files, to make a 'not found' error actionable."""
    found = []
    for folder in SEARCH_DIRS:
        d = PROJECT_ROOT / folder
        if d.is_dir():
            for f in sorted(d.glob("*.py")):
                found.append(str(f.relative_to(PROJECT_ROOT)))
    return found[:20]

app = FastAPI(title="Triage Agent UI")

FULL_LOG_RE = re.compile(r"Full log:\s*(.+)$")


def sse(event: str, data: dict) -> str:
    """Format one Server-Sent Event frame."""
    return f"event: {event}\ndata: {json.dumps(data)}\n\n"


async def run_triage(repo: str, issue: int):
    """Spawn triage.py and yield its output one line at a time."""
    script = find_triage_script()
    if script is None:
        seen = nearby_scripts()
        hint = ("Python files I can see: " + ", ".join(seen)) if seen else "No .py files found nearby."
        yield sse("error_event", {"message":
            f"Could not find triage.py under {PROJECT_ROOT}.\n{hint}\n"
            f"Set TRIAGE_SCRIPT in your .env to its path, for example "
            f"TRIAGE_SCRIPT=scripts/triage.py"})
        return

    rel = script.relative_to(PROJECT_ROOT) if script.is_relative_to(PROJECT_ROOT) else script
    cmd = [sys.executable, "-u", str(script), "--repo", repo, "--issue", str(issue)]
    shown = f"python {rel} --repo {repo} --issue {issue}"
    yield sse("log", {"line": f"$ {shown}", "stream": "meta"})

    # Run from the project root so `src/` imports and `logs/runs` behave as on the CLI.
    existing_path = os.environ.get("PYTHONPATH", "")
    py_path = str(PROJECT_ROOT) + (os.pathsep + existing_path if existing_path else "")
    env = {**os.environ, "PYTHONUNBUFFERED": "1", "PYTHONPATH": py_path}
    proc = await asyncio.create_subprocess_exec(
        *cmd,
        cwd=str(PROJECT_ROOT),
        env=env,
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.STDOUT,
    )

    run_path = None
    try:
        assert proc.stdout is not None
        async for raw in proc.stdout:
            line = raw.decode("utf-8", errors="replace").rstrip("\n")
            match = FULL_LOG_RE.search(line)
            if match:
                run_path = match.group(1).strip()
            yield sse("log", {"line": line, "stream": "out"})
    except asyncio.CancelledError:
        # Browser disconnected or the user hit Stop.
        proc.terminate()
        raise

    code = await proc.wait()

    summary = None
    if run_path:
        candidate = (PROJECT_ROOT / run_path).resolve()
        try:
            summary = json.loads(candidate.read_text())
        except (OSError, json.JSONDecodeError):
            summary = None

    yield sse("done", {"exit_code": code, "summary": summary})


@app.get("/api/triage")
async def triage_stream(
    repo: str = Query(..., min_length=3),
    issue: int = Query(..., ge=1),
):
    return StreamingResponse(
        run_triage(repo, issue),
        media_type="text/event-stream",
        headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
    )


@app.get("/api/defaults")
async def defaults():
    script = find_triage_script()
    return {
        "repo": os.getenv("SANDBOX_REPO", ""),
        "script": str(script) if script else None,
        "project_root": str(PROJECT_ROOT),
        "nearby": nearby_scripts() if script is None else [],
    }


@app.get("/image.jpg")
def get_background_image():
    image_path = Path(__file__).resolve().parent / "image.jpg"
    return FileResponse(image_path)

@app.get("/")
async def index():
    return FileResponse(STATIC / "index.html")


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)