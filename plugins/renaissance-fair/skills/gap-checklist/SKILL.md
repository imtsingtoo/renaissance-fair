---
name: gap-checklist
description: Questions this team once missed and an owner had to raise, for the team to answer itself. Use when interviewing an owner, writing or checking a spec, planning tests, or designing an app's architecture.
---

# Gap checklist

Each question is here because a team skipped it. They are for you to answer, not for the
owner. Work each one out from the goal of the app, who it is for, and what the owner has
already said here and in their other apps. If that does not settle it, look it up: how
similar apps handle it, and what official sources say. Expect many not to apply.

If one applies and the features do not handle it, that is a gap: fix it with the answer
you recommend, and record it as an assumption. Mark an important one `REVIEW`, so that the
owner can look at it later. Ask first only if a wrong guess could cost money, break a law,
hurt someone or not be undone.

Then read `${CLAUDE_PLUGIN_DATA}/learned.md` if it exists. It holds the questions learned
on this machine since, each marked with the job that should answer it.

## Before designing anything

- What do these people use for this today, and can their real content move to the app? If
  not, improve what they use instead of replacing it.
- What is the smallest piece that delivers the wish? Offer that first.
- Does each built-in feature you count on exist on their devices and in their language?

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
- If software accepts a page or a record as proof, could a stranger have written that part
  of it, such as a comment?
- Can one person use up a limit that everybody shares? Give urgent requests their own.
- Who reads the contact address, and how often? Promise no reply time they cannot keep.
- Could showing an address, a place or a name endanger someone, even if it is public
  elsewhere?
- Can each of these be seen where the need arises, or only by someone who hunts for it?
- Which words do these people use for themselves and for what they want? Use those.

## The owner's time

- What would running this take from the owner each week? Multiply the minutes of each
  manual step by how often it will happen. Unless they said otherwise, assume that they
  have a few minutes a week and want no daily chores.
- What can software check, and is there an official service made for that?
- Can a word in the request mean two things, such as "verified" or "automatic"? Write
  down which one you took, and show it to them.
- When something is missing or unclear, does it go back to the person asking, or become
  the owner's chore? Doing nothing should be safe.

## Over time

- How does each thing get in, get corrected, go out of date and leave?
- How does a person undo a mistake, and how do they leave?
- What does each person see after someone else acts?
- What happens when something outside the app fails?
- If a rule decides an order, progress or reminders, what does it do after weeks of use,
  for the ideal person and for the one who struggles most? Simulate it before settling it.
- What if someone carries on after a success or an error: save, change, save again?
- What if they leave while something loads, or the system closes the app in the middle of an
  edit? Try it with the largest real file.
- What would show that the app is reaching its goal? Keep a number only if you can name
  the decision it would change. Settle this before the privacy notice is written. "No
  cookies" does not mean that nobody is recognised.
- When a number is low, can the owner tell whether few people came or the counting broke?
- If the app links to other people's pages, are they still theirs? A page can load and
  belong to someone else by now.

## Behind the screen

- Will the code be public? If so, what do the data files and the git history show?
- When something is deleted, is it gone from raw files, caches, logs, the database's own
  side files and history, or only from the page?
- When a value is missing, could it arrive as 0 or as empty text, and be taken for real?
- If the app changes a setting that it does not own, does it record that it did? What if the
  setting was already on, is changed elsewhere, or the app is removed while it is on?
- If setup needs several permissions, what does the person see when only some are granted?
- Before the first install on a real device, can the source and the signing key be recovered
  without this computer?
- Do the rules that keep personal data out run on every saved file, including page titles
  and logs?

## Once strangers can open it

- If the app runs on a service's free plan, do that plan's limits, terms and data
  agreement allow what the app does? They can be weaker than the paid plan's.
  Look all of them up again if the plan moves to another service.
- Which laws and store rules apply? Use the `renaissance-fair:legal-standards` skill.
