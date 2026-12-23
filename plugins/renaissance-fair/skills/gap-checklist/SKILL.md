---
name: gap-checklist
description: Questions this team once missed and an owner had to raise. Use when interviewing an owner, writing or checking a spec, planning tests, or designing an app's architecture.
---

# Gap checklist

Each question is here because a team skipped it. Ask all of them, answer from the brief,
and expect many not to apply. If one applies and nothing answers it, that is a gap.

Then read `${CLAUDE_PLUGIN_DATA}/learned.md` if it exists. It holds the questions learned
on this machine since, each marked with the job that should ask it.

## Everyone the app touches

- Who is the app about, besides the people who use it? How do they find out they are in
  it, ask to be added, correct what it says, or have it removed?
- If the app picks or features someone, how does a person ask to be considered, and who
  decides?
- When someone asks for a change on behalf of a person or an organisation, how do we
  check that they speak for them?
- Can each of these be seen where the need arises, or only by someone who hunts for it?

## Over time

- How does each thing get in, get corrected, go out of date and leave?
- How does a person undo a mistake, and how do they leave?
- What does each person see after someone else acts?
- What happens when something outside the app fails?

## Once strangers can open it

- Which laws and store rules apply? Use the `renaissance-fair:legal-standards` skill.
