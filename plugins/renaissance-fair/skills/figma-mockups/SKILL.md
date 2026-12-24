---
name: figma-mockups
description: How to put mockups or built screens in the owner's Figma as editable layers, show the reasons beside them, and read back exactly what the owner changed. Use when the owner wants to edit or comment on a design in Figma.
---

# Figma mockups

The owner edits the design and the team works from their edits. Everything in the file goes
to Figma's servers, so use made-up people and data, never real personal data.

First check which seat the owner's account has. Figma limits how often a tool may use a
file, and a View seat gets only about 20 uses a month
([limits](https://developers.figma.com/docs/figma-mcp-server/rate-limits-access/)). Do as much as
possible in each call. Never upgrade the account: say what it would allow and let the
owner decide.

## Put the screens in

1. Start from the HTML mockup or the running app. Save each page as plain HTML with its
   computed styles, at phone width first, and turn SVG patterns into plain paths.
2. Figma has its own copies of fonts. Check locally how the lines wrap with Figma's
   version, because it may not have your exact cut.
3. Import with `html_to_figma`. Use whole pages, and a separate frame for each state.
4. Tidy with `use_figma`, so that it is easy to edit: layer names a person understands,
   shared colour variables, buttons that grow with their words, and pages that grow with
   their content.
5. Compare each page with the original by eye, and note the differences that Figma causes.

## Show the reasons

Put a card to the right of each page: what was decided and why, in one or two sentences
each. Take them from the design notes and `.studio/decisions.md`, never invent them
afterwards. A first card says how to work in the file: what to edit, what to leave alone,
and what to tell you when done.

## Read the owner's changes back

1. When a page is ready for the owner, make a second Figma page called "As built" with
   `scripts/make-baseline.js`. It copies every layer and keeps the original's id in the name.
   Save the colours it returns. Later edits of your own go on both pages, or they look like
   the owner's.
2. When the owner says they are done, run `scripts/find-changes.js`. It lists changed words,
   colours, sizes and spacing, and what was added or removed. A layer that only moved was
   usually pushed by another change. Compare the colours it returns with the saved ones: a
   changed shared colour does not show up in the layers. Read their comments with
   `get_comments`.
3. List the changes back to the owner in plain words before building them. Leave out
   differences that Figma caused.
4. Their edits win. If one breaks an approved criterion or the accessibility standards, say
   which and why, and offer another way. A change in what the app does is a feature
   change, so it needs their approval like any other.
5. After building, delete the "As built" page and make it again, so that the next round
   starts clean.

Both scripts run through `use_figma`. Set `WORK` at the top of each to the name of the page
that the owner edits.
