---
name: leon
description: Recall lessons from the owner's Leon knowledge base before app work, and save new ones after it. Use at the start and end of discovery and build runs, and when the owner corrects the team.
---

# Leon

Leon is the owner's long-term memory. This skill makes each app start with what
earlier apps taught.

The vault is `${user_config.leon_vault}`. If that is empty, look for a path in the
project's instructions, and otherwise ask the owner once. If there is no vault,
carry on with `.studio/lessons.md` alone and say so in the final report.

Read `_brain/BRAIN.md` in the vault first. It is the rulebook and wins over this
file. The active entries in its corrections log apply to the whole team.

## Recall

Do this once per run and write the result down. Agents that do not know they are
missing context never go looking for it, so hand it to them.

1. Follow Leon's Query workflow for the app's subject, its platform and stack, and
   the kind of screens it has.
2. Write `.studio/lessons.md` with at most 15 items under **Rules from the owner**,
   **Mistakes to avoid** and **Designs that worked**. Give each its Leon page name.
3. Leave out anything that does not bear on this app. Mark low-confidence pages.

## Save

During the work, add each lesson the agents report to `.studio/lessons.md` under
**New**, with its evidence: the defect, the review finding or the pull request.

At the end of the run, file the new ones using Leon's Ingest workflow:

- Keep a lesson only if it has evidence and would change what someone does on a
  different app. Drop the rest.
- Run `candidates` first. Growing an existing page beats making a new one.
- State a mistake as: what happened, the cause, the rule, the check that catches it.
- State a design as: the problem, what was done, why it worked, when not to use it.
- Write one episode page for the run and at most two new concept pages. Put any
  others in `_brain/inbox/` for the owner to review.
- When a new lesson contradicts a page, follow Leon's `contradicts` rule. Do not
  overwrite.
- Finish with `brain.py reindex`, then `brain.py lint`.

Save lessons, not app data: no secrets, personal data or source code.

## Corrections

When the owner corrects the team or states a preference, run Leon's Capture
workflow straight away, quoting them. The corrections log is only for the owner's
words, never for mistakes the team found itself.
