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
- Who is missing from the data, and what do they see when they look for themselves?
- If the app picks or features someone, how does a person ask to be considered, and who
  decides?
- When someone asks for a change on behalf of a person or an organisation, how do we
  check that they speak for them? A contact that they supply proves nothing, and holding
  a mailbox does not prove who they are. Say who decides when it is unclear, and what is
  never collected.
- Could a removal or a report be used to hide or hurt someone? Give it a limit and a way
  back.
- Who reads the contact address, and how often? Promise no reply time they cannot keep.
- Could showing an address, a place or a name endanger someone, even if it is public
  elsewhere?
- Can each of these be seen where the need arises, or only by someone who hunts for it?
- Which words do these people use for themselves and for what they want? Use those.

## The owner's time

- How many minutes a week does the owner have for this app? Ask for a number, then
  multiply the minutes of each manual step by how often it will happen.
- What can software check, and is there an official service made for that?
- When something is missing or unclear, does it go back to the person asking, or become
  the owner's chore? Doing nothing should be safe.

## Over time

- How does each thing get in, get corrected, go out of date and leave?
- How does a person undo a mistake, and how do they leave?
- What does each person see after someone else acts?
- What happens when something outside the app fails?
- How will the owner know whether the app is working? For each number, ask what they
  would do differently because of it, and drop it if there is no answer. Settle this
  before the privacy notice is written. "No cookies" does not mean that nobody is
  recognised.
- If the app links to other people's pages, are they still theirs? A page can load and
  belong to someone else by now.

## Behind the screen

- Will the code be public? If so, what do the data files and the git history show?
- When something is deleted, is it gone from raw files, caches, logs and history, or only
  from the page?
- Do the rules that keep personal data out run on every saved file, including page titles
  and logs?

## Once strangers can open it

- Which laws and store rules apply? Use the `renaissance-fair:legal-standards` skill.
