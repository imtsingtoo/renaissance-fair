#!/usr/bin/env python3
"""Shows where an app's tokens went, from the observations that observe.py recorded."""

import argparse
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

from observe import app_folder, app_name

# From https://platform.claude.com/docs/en/about-claude/pricing (December 2026): dollars per
# million fresh input tokens, and what other kinds of token cost relative to those.
MODEL_PRICE = {"fable": 8, "opus": 4, "sonnet": 2, "haiku": 0.1}
RELATIVE_PRICE = {
    "fresh": 1,
    "cache_write": 1.25,
    "cache_write_hour": 2,
    "cache_read": 0.05,
    "output": 5,
}
KIND_NAMES = {
    "fresh": "New input",
    "cache_write": "Input saved for five minutes",
    "cache_write_hour": "Input saved for an hour",
    "cache_read": "Context read again",
    "output": "Written by the agent",
}


def load(data_folder, app, since=""):
    """Totals are cumulative, so only the latest line for each agent counts."""
    latest = {}
    for log in sorted((Path(data_folder) / "observations").glob("*.jsonl")):
        for line in log.read_text(encoding="utf-8").splitlines():
            observation = json.loads(line)
            if observation["app"] == app and observation["at"] >= since:
                latest[observation["session"], observation["agent_id"]] = observation
    return list(latest.values())


def model_price(observation):
    model = observation.get("model") or ""
    prices = (price for family, price in MODEL_PRICE.items() if family in model)
    return next(prices, MODEL_PRICE["opus"])


def cost(observations, kinds=RELATIVE_PRICE):
    return sum(
        each.get("tokens", {}).get(kind, 0) * RELATIVE_PRICE[kind] * model_price(each)
        for each in observations
        for kind in kinds
    )


def table(title, headings, rows):
    lines = [headings, ["---"] * len(headings), *rows]
    return "\n".join([f"## {title}", "", *(f"| {' | '.join(map(str, line))} |" for line in lines)])


def percent(part, whole):
    return f"{part / whole:.0%}" if whole else "0%"


def spending(title, heading, observations, name_of):
    groups = defaultdict(list)
    for observation in observations:
        groups[name_of(observation)].append(observation)
    ranked = sorted(groups.items(), key=lambda item: cost(item[1]), reverse=True)
    return table(
        title,
        [heading, "Runs", "Tokens", "Written", "Share of cost"],
        [
            (
                name,
                len(group),
                f"{totals_of(group).total():,}",
                f"{totals_of(group)['output']:,}",
                percent(cost(group), cost(observations)),
            )
            for name, group in ranked
        ],
    )


def totals_of(observations):
    return sum((Counter(each.get("tokens", {})) for each in observations), Counter())


def by_kind(observations):
    tokens = totals_of(observations)
    return table(
        "By kind of token",
        ["Kind", "Tokens", "Share of cost"],
        [
            (name, f"{tokens[kind]:,}", percent(cost(observations, [kind]), cost(observations)))
            for kind, name in KIND_NAMES.items()
        ],
    )


def by_tool(observations):
    calls, read = Counter(), Counter()
    for observation in observations:
        calls.update(observation.get("calls_by_tool", {}))
        read.update(observation.get("read_by_tool", {}))
    return table(
        "What the tools brought in",
        ["Tool", "Calls", "Tokens read (estimate)"],
        [(name, calls[name], f"{count:,}") for name, count in read.most_common(10)],
    )


def largest_runs(observations):
    ranked = sorted(observations, key=lambda each: cost([each]), reverse=True)
    return table(
        "Most expensive runs",
        ["Agent", "Work", "Replies", "Largest context", "Share of cost"],
        [
            (
                agent_name(each),
                work_name(each),
                each.get("replies", 0),
                f"{each.get('largest_context', 0):,}",
                percent(cost([each]), cost(observations)),
            )
            for each in ranked[:5]
        ],
    )


def agent_name(observation):
    return (observation["agent"] or "unknown").removeprefix("renaissance-fair:")


def job_name(observation):
    agent, job = agent_name(observation), observation.get("job")
    return f"{agent}: {job}" if job else agent


def work_name(observation):
    parts = (observation.get(part) for part in ("job", "feature", "task"))
    return " ".join(part for part in parts if part) or "-"


def report(app, observations):
    if not observations:
        return f"No agent runs recorded for {app} yet."
    unmeasured = sum("tokens" not in each for each in observations)
    sections = [
        f"# Where the tokens went: {app}",
        f"{len(observations)} runs, {totals_of(observations).total():,} tokens. Share of cost weighs each "
        "kind of token by its price on the model used.",
        spending("By agent", "Agent", observations, agent_name),
        spending("By job", "Job", observations, job_name),
        spending("By feature", "Feature", observations, lambda each: each.get("feature", "Not tied to one")),
        by_kind(observations),
        by_tool(observations),
        largest_runs(observations),
    ]
    if unmeasured:
        sections.append(f"{unmeasured} runs left no transcript, so their tokens are missing.")
    return "\n\n".join(sections)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data_folder", help="the plugin's data folder")
    parser.add_argument("--since", default="", help="only runs from this date on, as YYYY-MM-DD")
    options = parser.parse_args()
    folder = app_folder(Path.cwd())
    if not folder:
        sys.exit("usage: run this inside an app that has a .studio folder")
    app = app_name(folder)
    print(report(app, load(options.data_folder, app, options.since)))


if __name__ == "__main__":
    main()
