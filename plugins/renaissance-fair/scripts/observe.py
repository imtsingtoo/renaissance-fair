#!/usr/bin/env python3
"""Hook that records what each agent on an app spent and reported, for Luca to read later."""

import json
import os
import re
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

LEAD = "lead"
CHARACTERS_PER_TOKEN = 4  # Rough: transcripts give tokens for a whole reply, not for each tool result.
LABEL = re.compile(r"\[(?P<job>[A-Za-z]+)(?: (?P<feature>F\d+))?(?: (?P<task>TASK-\d+))?\]", re.I)


def app_folder(folder):
    folder = Path(folder)
    return next((each for each in (folder, *folder.parents) if (each / ".studio").is_dir()), None)


def app_name(folder):
    """The ledger's name is the same in every worktree of an app, while folder names differ."""
    ledger = folder / ".studio/features.json"
    if ledger.is_file():
        return json.loads(ledger.read_text(encoding="utf-8"))["app"]
    return folder.name


def messages(lines, is_lead):
    for line in lines:
        try:
            entry = json.loads(line)
        except ValueError:
            continue
        message = entry.get("message") if isinstance(entry, dict) else None
        if isinstance(message, dict) and not (is_lead and entry.get("isSidechain")):
            yield message


def blocks(message, kind):
    content = message.get("content")
    if not isinstance(content, list):
        return []
    return [block for block in content if isinstance(block, dict) and block.get("type") == kind]


def text_of(message):
    content = message.get("content")
    if isinstance(content, str):
        return content
    return "\n".join(block["text"] for block in blocks(message, "text"))


def token_kinds(usage):
    kept_for_an_hour = (usage.get("cache_creation") or {}).get("ephemeral_1h_input_tokens", 0)
    return Counter(
        fresh=usage.get("input_tokens", 0),
        cache_write=usage.get("cache_creation_input_tokens", 0) - kept_for_an_hour,
        cache_write_hour=kept_for_an_hour,
        cache_read=usage.get("cache_read_input_tokens", 0),
        output=usage.get("output_tokens", 0),
    )


def summarise(lines, is_lead=False):
    """Total a transcript. A reply spans several lines that repeat its usage, so count it once."""
    usage_by_reply, tool_names = {}, {}
    calls, characters_read = Counter(), Counter()
    instructions, model = None, None
    for message in messages(lines, is_lead):
        if message.get("role") == "assistant":
            usage_by_reply[message.get("id")] = token_kinds(message.get("usage") or {})
            model = message.get("model", model)
            for call in blocks(message, "tool_use"):
                tool_names[call.get("id")] = call["name"]
                calls[call["name"]] += 1
        else:
            instructions = text_of(message) if instructions is None else instructions
            for result in blocks(message, "tool_result"):
                name = tool_names.get(result.get("tool_use_id"), "unknown")
                characters_read[name] += len(json.dumps(result.get("content")))

    replies = usage_by_reply.values()
    return {
        "model": model,
        "replies": len(replies),
        "tokens": dict(sum(replies, Counter())),
        "largest_context": max((sum(kinds.values()) - kinds["output"] for kinds in replies), default=0),
        "calls_by_tool": dict(calls),
        "read_by_tool": {
            name: count // CHARACTERS_PER_TOKEN for name, count in characters_read.items()
        },
        **({} if is_lead else label(instructions or "")),
    }


def label(instructions):
    """The lead starts an agent's instructions with a label such as [Implement F3 TASK-7]."""
    found = LABEL.match(instructions.strip())
    return {name: value for name, value in found.groupdict().items() if value} if found else {}


def observe(event, app, now):
    is_lead = event["hook_event_name"] == "Stop"
    transcript = Path(event.get("transcript_path" if is_lead else "agent_transcript_path") or "")
    observation = {
        "at": now,
        "app": app,
        "session": event["session_id"],
        "agent_id": LEAD if is_lead else event.get("agent_id"),
        "agent": LEAD if is_lead else event.get("agent_type"),
        "transcript": str(transcript),
    }
    if not is_lead:
        observation["report"] = event.get("last_assistant_message")
    if transcript.is_file():
        with transcript.open(encoding="utf-8") as lines:
            observation.update(summarise(lines, is_lead))
    return observation


def record(event, data_folder, now):
    folder = app_folder(event["cwd"])
    if not folder:
        return
    log = Path(data_folder) / "observations" / f"{event['session_id']}.jsonl"
    log.parent.mkdir(parents=True, exist_ok=True)
    with log.open("a", encoding="utf-8") as lines:
        lines.write(json.dumps(observe(event, app_name(folder), now), ensure_ascii=False) + "\n")


def main():
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    record(json.load(sys.stdin), os.environ["CLAUDE_PLUGIN_DATA"], now)


if __name__ == "__main__":
    try:
        main()
    except Exception as error:  # Watching must never interrupt the agents being watched.
        print(f"observe: {error}", file=sys.stderr)
