#!/usr/bin/env python3
"""Records how each agent on an app worked, so that Leon can watch without taking part."""

import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

OBSERVER = "app-studio:leon"


def is_watched(event):
    if event.get("agent_type") == OBSERVER:
        return False
    folder = Path(event.get("cwd", "."))
    return any((parent / ".studio").is_dir() for parent in (folder, *folder.parents))


def effort(transcript):
    """Count tokens once per reply: a reply spans several lines that repeat its usage."""
    usage_by_reply, tool_calls = {}, 0
    for line in transcript:
        try:
            message = json.loads(line).get("message") or {}
        except (ValueError, AttributeError):
            continue
        if not isinstance(message, dict) or message.get("role") != "assistant":
            continue
        usage_by_reply[message.get("id")] = message.get("usage") or {}
        content = message.get("content")
        if isinstance(content, list):
            tool_calls += sum(block.get("type") == "tool_use" for block in content)
    replies = usage_by_reply.values()
    return {
        "replies": len(replies),
        "tool_calls": tool_calls,
        "output_tokens": sum(usage.get("output_tokens", 0) for usage in replies),
        "largest_context": max(map(context_size, replies), default=0),
    }


def context_size(usage):
    return sum(
        usage.get(part, 0)
        for part in ("input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens")
    )


def observe(event, now):
    observation = {
        "at": now,
        "app": event.get("cwd"),
        "agent": event.get("agent_type"),
        "report": event.get("last_assistant_message"),
        "transcript": event.get("agent_transcript_path"),
    }
    transcript = Path(observation["transcript"] or "")
    if transcript.is_file():
        with transcript.open(encoding="utf-8") as lines:
            observation.update(effort(lines))
    return observation


def record(event, data_folder, now):
    if not is_watched(event):
        return
    file = Path(data_folder) / "observations" / f"{event['session_id']}.jsonl"
    file.parent.mkdir(parents=True, exist_ok=True)
    with file.open("a", encoding="utf-8") as log:
        log.write(json.dumps(observe(event, now), ensure_ascii=False) + "\n")


def main():
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    record(json.load(sys.stdin), os.environ["CLAUDE_PLUGIN_DATA"], now)


if __name__ == "__main__":
    try:
        main()
    except Exception as error:  # Watching must never interrupt the agents being watched.
        print(f"observe: {error}", file=sys.stderr)
