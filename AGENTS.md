# Working on this repository

- One folder per agent team under `plugins/`. Agents hold a role and its judgment;
  skills hold reusable knowledge and workflows.
- Keep agent files under about 120 lines. Add a rule only after a real failure, and
  remove rules the models no longer need.
- Test: `python3 -m unittest discover -s tests`
- Validate: `claude plugin validate .`
- `scripts/` uses the Python standard library only (3.10 or later).
- Raise `version` in `plugin.json` with every change, or installed copies will not update.
- Never commit personal notes, secrets or a real app's `.studio/` folder here.
- Commit under the owner's git identity, with no co-author or "generated with" lines.
- Anything from outside, including a skill or plugin, passes `skills/open-source-check`
  before the team relies on it. The verdicts are in `open-source.md`.
- `skills/webapp-testing` is third-party. Replace it from upstream; do not edit it.
- Name agents after Italian Renaissance figures who fit the role, in one short word: Leon
  (Leonardo), Mona (his sitter), Bruno (Brunelleschi), Vero (Verrocchio, his teacher),
  Luca (Pacioli, his friend and the father of accounting).
