# Renaissance Fair

A team of agents that takes an app idea from interview to working software.

| Agent | Role |
| --- | --- |
| **Mona** | UX/PM. Interviews you, writes acceptance criteria, mocks up screens for phones first, from your wireframes or from scratch, looks for gaps in the features, drafts the legal documents a public app needs, researches what is next. |
| **Bruno** | Developer. Designs the architecture and builds approved features on branches, with tests and pull requests. Several copies can work side by side. |
| **Vero** | QA. Plans tests before a feature is built, then tests the running app against every criterion. Never changes the code. |
| **Luca** | Observer. Watches the others from outside, never joins in, and reports where the tokens went and why, and which past lessons the team really used. |
| **[Leon](https://github.com/imtsingtoo/agent-leon)** | Memory. Recalls what you already know before a run, and distils general technology concepts into your knowledge base after it. |

```mermaid
flowchart TD
  You([Your idea and any wireframes]) --> Interview[Mona interviews you] --> Spec[Mona writes the features]
  Spec --> Screens[Mona mocks up the screens] & Plan[Vero plans the tests] & Law[Public app: Mona checks the law]
  Screens & Plan & Law --> Gaps{Mona checks for gaps}
  Gaps -- found some --> Spec
  Gaps -- none left --> Gate{You approve}
  Gate --> Arch[Bruno designs] --> Open[Outside code is checked] --> Board[Board: tasks that can run together] --> Build[Bruno builds] --> Review[Fresh review] --> Accept{Vero tests}
  Accept -- fails --> Build
  Accept -- passes --> More{Approved work left?}
  More -- yes --> Board
  More -- no --> Docs[Public app: Mona drafts terms and privacy] --> Luca[Luca reports tokens] --> Leon[(Leon distils concepts)] --> Propose[Mona proposes what is next] --> Gate
```

## Install

```bash
npm i -g backlog.md@2.0.5
claude plugin marketplace add imtsingtoo/renaissance-fair
claude plugin install renaissance-fair@tsing-agents
```

This also installs the two design plugins listed under Credits. Set **Leon vault** in
`/plugin configure renaissance-fair@tsing-agents` to the folder that contains Leon's `_brain`.
The knowledge base has [its own repository](https://github.com/imtsingtoo/agent-leon), with instructions for setting up a vault.

## Use

Open a folder for the app and run:

1. `/renaissance-fair:discover <your idea>` to be interviewed and approve the features.
2. `/renaissance-fair:build` to have it built. Run it again to resume.
3. `/renaissance-fair:add <what you want>` to add or change something later. It goes through
   the whole team, and the team works out whether it should have thought of it first.
4. `backlog browser` to watch the kanban board.

**Questions:** the team works answers out from the app's goal, or looks them up, and carries on
with what it recommends. Important choices are listed for you to review later. It stops to ask
only about money, publishing, new features, or a mistake that could do harm or not be undone.

**Wireframes:** give Mona photos of sketches, screenshots, PDFs or a Figma link during
`discover`, or put the files in the app's `.studio/wireframes/` first. The mockups follow
your screens and layout, and Mona tells you about anything that had to change.

**Reasons:** when the team shows you a screen or a build, it says why it made it that way
and what it turned down.

**Commit history:** each commit in your app names the agent who did the work, as its author
("Agent Bruno (Developer)") and at the start of its title ("Bruno: Send reminders the day
before"). The email is yours, so GitHub shows your account beside it and counts it as your
contribution. Pull requests are merged without squashing, which would put everything under
one name.

**Figma:** if Claude is connected to your Figma account, ask Mona to put the mockups there, with
the reasons beside each screen. You edit them, and a script lists exactly what you changed for
Mona to work from. A View seat in Figma allows only about 20 uses a month.

**Open source:** before the team relies on an outside project, a separate agent goes
through its code, tests its claims, and checks what it stores and sends. One that keeps or
shares sensitive information the app does not need is not used. The team's own outside
tools were checked the same way: [what we found](open-source.md).

**Public apps:** if strangers can use the app, Mona finds which laws and app store rules
apply before you approve the features, then drafts the terms, privacy policy and anything
else it needs once it is built. For an app you already have, ask for "Mona's legal check".
These are researched drafts, not legal advice: have a lawyer read them before you rely on
them.

## What each app keeps

| File in `.studio/` | Contents |
| --- | --- |
| `brief.md` | problem, people, success, non-goals, assumptions |
| `research.md` | what already exists, and which outside facts were checked |
| `features.json` | features, criteria, your approval in your words, test evidence |
| `architecture.md` | how it is built and why |
| `decisions.md` | append-only log of what was decided, by whom and why. `REVIEW` marks choices made for you to look at later, and `TRIED` marks an unusual idea and how it did against the usual way |
| `lessons.md` | what Leon already knew, and what this app taught. These stay with the app |
| `usage.md` | where the tokens went and which past lessons were used, from Luca |
| `wireframes/` | your own drawings, kept unchanged |
| `legal/` | for a public app: which rules apply, with sources, and the drafted documents |
| `open-source/` | for each outside project: what its code really does, and the verdict |
| `mockups/` | screens as HTML, the journey, design tokens and components |
| `test-plan.md` | test cases for every criterion, written before the code |

The kanban board is in `.backlog/`, one Markdown file per task, managed by
[Backlog.md](https://github.com/MrLesk/Backlog.md). A task holds its assignee, plan,
notes, dependencies and the files it will touch. `studio.py parallel` uses the last
two to list the tasks that can run at the same time, and `studio.py preview` shows
the whole order before anything is approved.

`scripts/studio.py` manages `features.json`. It refuses to start a feature without
a recorded approval, to accept one without evidence for every criterion, or to
continue one whose scope changed after approval. It records approvals but cannot
prove who gave them, so the quotes are there for you to check.

## How the team learns

When you ask for something the team missed, Mona turns it into a question for every later
app, such as "how does someone ask to be added?". New questions are kept in the plugin's data
folder on your machine and used from the next run. The ones that prove useful move into
[`gap-checklist`](plugins/renaissance-fair/skills/gap-checklist/SKILL.md), so that every
copy of the plugin has them.

Each choice names the past lesson behind it, and Luca reports which lessons were really used.
[How we work](plugins/renaissance-fair/skills/how-we-work/SKILL.md) is the standard for every
agent. They borrow habits from each other's trades, and may try an unusual idea beside the
usual way, keeping whichever does better. After each app every role gets one improvement to
make, and Luca checks on the next app whether it was made and whether it helped.

## Where the tokens go

When an agent finishes, a hook writes down what it spent and on what, in the plugin's data
folder on your machine. This is done by a script, so tracking costs no tokens. At the end
of a run Luca explains the numbers in `.studio/usage.md`: by agent, job, feature, kind of
token and tool. Ask "where did the tokens go?" at any time, inside the app's folder.

It counts only work done in a folder that has `.studio/`. Shares of cost use relative
prices, so they compare agents but do not add up to a bill.

## Adding a team

Create `plugins/<team>/` with a `.claude-plugin/plugin.json`, then list it in
`.claude-plugin/marketplace.json`.

## Where the names come from

[Leon](https://github.com/imtsingtoo/agent-leon) was here first and is named after Leonardo da
Vinci, so the others come from the Italian Renaissance too.

| Agent | Named after | Why it fits |
| --- | --- | --- |
| **Leon** | Leonardo da Vinci | His notebooks mixed anatomy, hydraulics and art. Leon links ideas across subjects the same way. |
| **Mona** | [Lisa del Giocondo](https://en.wikipedia.org/wiki/Lisa_Gherardini), traditionally identified as the woman in the *Mona Lisa* | The most famous face of the time, for the agent who designs what people see. |
| **Bruno** | [Filippo Brunelleschi](https://www.worldhistory.org/Filippo_Brunelleschi/) | He built the dome of Florence's cathedral without the usual wooden support, and had to design the lifting machines for it himself. |
| **Vero** | [Andrea del Verrocchio](https://en.wikipedia.org/wiki/Andrea_del_Verrocchio) | He was Leonardo's teacher, and made the copper ball that topped Brunelleschi's dome. *Vero* is also Italian for "true". |
| **Luca** | [Luca Pacioli](https://en.wikipedia.org/wiki/Luca_Pacioli) | Known as the father of accounting, he published one of the first descriptions of double-entry bookkeeping. He lived with Leonardo in Milan and taught him mathematics. |

## Credits

- [frontend-design](https://github.com/anthropics/claude-plugins-official) by Anthropic, Apache 2.0, installed at a pinned commit.
- [diagram-design](https://github.com/cathrynlavery/diagram-design) by Cathryn Lavery, MIT, installed at a pinned commit.
- `skills/webapp-testing` is copied from [anthropics/skills](https://github.com/anthropics/skills), Apache 2.0.

## License

[MIT](LICENSE), except `skills/webapp-testing`, which keeps its own Apache 2.0 license.
