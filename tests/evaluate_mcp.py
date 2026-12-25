"""Agent evaluation of the MCP server: can a model solve real tasks with it?

    uv run python tests/evaluate_mcp.py [--model MODEL]

Needs a signed-in Claude Code CLI. Run it before a release and after every change
to a tool name, description, or schema. Code checks each outcome: the answer has the
expected facts, and the agent called one of the expected tools.

Each task has a limit for cost, time, and tool calls. A run that reaches one ends as
failed. The agent works in an empty directory, so it cannot read the expected answers.
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
import threading
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
TASKS = ROOT / "tests/fixtures/mcp/evaluation.json"
MAX_USD = "0.25"
MAX_SECONDS = 180
MAX_CALLS = 10
MAX_REPEATS = 5  # the same call with the same arguments in a row


def ask(claude: str, model: str, task: str) -> tuple[str, set[str]]:
    """Give one task to a fresh agent and return its answer and the tools it used."""
    server = {
        "command": "uv",
        "args": ["run", "--script", f"{ROOT}/mcp/brand_server.py"],
    }
    command = [
        *(claude, "-p", task, "--model", model),
        *("--mcp-config", json.dumps({"mcpServers": {"brand": server}})),
        *("--strict-mcp-config", "--tools", "", "--allowedTools", "mcp__brand"),
        *("--output-format", "stream-json", "--verbose"),
        *("--max-budget-usd", MAX_USD),
    ]
    answer: str | None = None
    calls: list[tuple[str, str]] = []
    # An empty directory: the agent has to use the server, not this repository.
    with (
        tempfile.TemporaryDirectory() as empty,
        subprocess.Popen(  # noqa: S603 - fixed command, tasks from this repository
            command,
            cwd=empty,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            text=True,
        ) as run,
    ):
        timer = threading.Timer(MAX_SECONDS, run.kill)
        timer.start()
        try:
            for line in run.stdout or ():
                event: dict[str, Any] = json.loads(line)
                if event["type"] == "assistant":
                    for block in event["message"]["content"]:
                        if block["type"] == "tool_use":
                            arguments = json.dumps(block["input"], sort_keys=True)
                            calls.append((block["name"], arguments))
                            check_limits(calls)
                elif event["type"] == "result":
                    if event["is_error"]:
                        raise RuntimeError(event.get("result") or event["subtype"])
                    answer = event["result"]
        finally:
            timer.cancel()
            run.kill()
    if answer is None:
        raise RuntimeError(f"no answer; the limit is {MAX_SECONDS} seconds")
    return answer, {name.removeprefix("mcp__brand__") for name, _ in calls}


def check_limits(calls: list[tuple[str, str]]) -> None:
    """Stop an agent that calls too many tools or repeats itself."""
    if len(calls) > MAX_CALLS:
        raise RuntimeError(f"stopped after {MAX_CALLS} tool calls")
    if len(calls) >= MAX_REPEATS and len(set(calls[-MAX_REPEATS:])) == 1:
        raise RuntimeError(f"stopped after {MAX_REPEATS} identical tool calls")


def main() -> int:
    """Run every task once and report the failures."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", default="claude-haiku-5-5")
    model = parser.parse_args().model
    claude = shutil.which("claude")
    if claude is None:
        print("The Claude Code CLI is not installed.", file=sys.stderr)
        return 2
    tasks: list[dict[str, Any]] = json.loads(TASKS.read_text(encoding="utf-8"))
    if not tasks:
        print("There are no tasks to evaluate.", file=sys.stderr)
        return 1
    failed = 0
    for task in tasks:
        answer, tools = ask(claude, model, task["task"])
        found = answer.lower()
        missing = [part for part in task["answer_contains"] if part not in found]
        used = tools & set(task["tools"])
        if missing or not used:
            failed += 1
            print(
                f"FAILED  {task['task']}\n  tools: {sorted(tools)}\n  answer: {answer}"
            )
        else:
            print(f"ok      {task['task']}")
    print(f"{len(tasks) - failed} of {len(tasks)} tasks solved with {model}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
