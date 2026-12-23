# Outside tools the team uses

Checked 23 December 2026 with the [open-source-check](plugins/renaissance-fair/skills/open-source-check/SKILL.md)
method. A check lowers the risk. It cannot prove that something is safe.

| Tool | Verdict | Version |
| --- | --- | --- |
| [Backlog.md](#backlogmd) | Use it | 2.0.5, [`eadc94e`](https://github.com/MrLesk/Backlog.md/tree/eadc94ecff417a8180e1ed66c14f05220e2e5b7f) |
| [diagram-design](#diagram-design) | Use it only without Google Fonts | [`aadb033`](https://github.com/cathrynlavery/diagram-design/tree/aadb0331b392a43329d6bae45f5976e22a519a24) |
| [frontend-design](#frontend-design-and-webapp-testing) | Use it | [`c9308d8`](https://github.com/anthropics/claude-plugins-official/tree/c9308d8f85c0dd11919e9c9620743e5246980241/plugins/frontend-design) |
| [Playwright](#playwright) | Use it with made-up data only; partly checked | 1.66.1 |
| [webapp-testing](#frontend-design-and-webapp-testing) | Use it | [`719bc4d`](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070/skills/webapp-testing) |

## Backlog.md

The kanban board: a program that runs on your computer.

| Claim | Result |
| --- | --- |
| "Runs 100% locally with no server, account, or telemetry" | True in our test. Creating, listing and viewing tasks made no outside connection, and its web page loaded nothing from other sites and set no cookies. |
| Remote Git sync is optional | True. It is on by default and [runs `git fetch`](https://github.com/MrLesk/Backlog.md/blob/eadc94ecff417a8180e1ed66c14f05220e2e5b7f/src/git/operations.ts#L774) from the app's own repository. We found no code that pushes. |
| The web board listens only on your computer | True. It also refused requests that pretended to come from another website. |

- **Stores:** tasks as plain files in the app's repository, so whoever can read the
  repository can read them. Never put personal data or passwords in a task.
- **Sends:** nothing, apart from that `git fetch`. `remote_operations: false` stops it.
- **Install:** no script runs on install. The published record names this commit as the source
  of the build. npm lists no known vulnerabilities.
- **Not checked:** the cryptographic signature on that record, the source of the libraries
  built into the program, and the Mac version while running. We ran the Linux one.

## diagram-design

Instructions, templates and small scripts for drawing diagrams.

| Claim | Result |
| --- | --- |
| "No server, no accounts, no analytics, and no telemetry" | True of the scripts we searched. |
| Diagrams load fonts from Google (its own [privacy page](https://github.com/cathrynlavery/diagram-design/blob/aadb0331b392a43329d6bae45f5976e22a519a24/PRIVACY.md) says so) | True. Opening the standard template contacted two Google sites, which gives Google the viewer's IP address. |
| Problem reports stay on your computer until approved | True in the code: sending one takes a separate `--submit`. |

- **Required setting:** remove the Google Fonts link from every diagram, then run its
  `self_check.py --offline`, which fails if the link is still there. Without the link, the
  same template contacted nobody.
- **Never:** run `report_issue.py` with `--submit` or `--check-duplicates`. Both send text to
  GitHub, and the first makes it public.
- **Not checked:** every script line by line, or the import tools with hostile files.

## frontend-design and webapp-testing

Both are by Anthropic. frontend-design is written instructions with no code.
webapp-testing is instructions, three examples and one script that starts a local server
and stops it again. We read all of both. Neither stores or sends anything, and our copy of
webapp-testing matches the original.

## Playwright

The browser tool by Microsoft that webapp-testing drives. **Partly checked:** version 1.66.1
opened a local page and, in a 12 second test, connected to nothing else. We did not read
its code. Installing its browsers downloads them from Microsoft. Test with made-up data
only.
