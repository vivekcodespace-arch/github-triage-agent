"""Triage one issue and save the AgentRun to disk."""
import argparse
import json
import logging
import os
from pathlib import Path
from dotenv import load_dotenv

from src.agent import triage_issue

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)

RUNS_DIR = Path("logs/runs")
RUNS_DIR.mkdir(parents=True, exist_ok=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", default=os.getenv("SANDBOX_REPO"))
    parser.add_argument("--issue", type=int, required=True)
    args = parser.parse_args()

    if not args.repo:
        raise SystemExit("Set --repo or SANDBOX_REPO in .env")

    run = triage_issue(args.repo, args.issue)

    # Persist the full run
    run_path = RUNS_DIR / f"{run.started_at.replace(':', '-')}_{args.issue}.json"
    run_path.write_text(json.dumps(run.to_dict(), indent=2, default=str))

    print(f"\n=== Triage Complete ===")
    print(f"  Success: {run.success}")
    print(f"  Iterations: {run.iterations}")
    print(f"  Labels applied: {run.labels_applied}")
    print(f"  Comment posted: {run.comment_posted}")
    print(f"  Tokens: {run.input_tokens} in / {run.output_tokens} out")
    print(f"  Estimated cost: ${run.estimated_cost_usd:.6f}")
    print(f"  Full log: {run_path}")
    if run.error:
        print(f"  ERROR: {run.error}")


if __name__ == "__main__":
    main()