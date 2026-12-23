---
name: legal-standards
description: What a public app owes the people who use it and the people it writes about, and how to draft its terms, privacy policy and other legal documents. Use when an app will be open to anyone beyond the owner's own circle, or when the owner asks about terms, privacy or legal risk.
---

# Legal standards

The aim is fewer reasons to be sued and a better position if it happens. No document
prevents a lawsuit, so never tell the owner that one does. You are not a lawyer: these
are researched drafts, and the owner decides what to publish and when to pay for advice.

An app is public if anyone the owner does not know can open it. A private app needs
none of this until that changes.

## Check, before the features are approved

Rules often need features, such as deleting an account, so find them while the scope is
still open. Write `.studio/legal/review.md`:

1. **Facts.** Who runs the app and where, which countries it serves, whether it makes
   money, the youngest likely user, what it collects, which services receive it, what it
   publishes, and where that came from. Take these from the brief and the code. Ask the
   owner for the rest.
2. **What applies.** Go through the table below and record yes, no or unsure for every
   row, with the reason. Then search for rules in the app's own field and countries: the
   table is written mainly from the United States, and it is not complete.
3. **Features needed.** Return these as proposed features or criteria.
4. **For the owner.** The questions, and what a lawyer should look at first.

Open the official source for every rule you rely on and note the date. Laws change and
courts suspend them, so the table tells you where to look, not what is in force. If you
cannot confirm a rule, say so. Never cite a law from memory.

| If the app | Look into | Start from |
| --- | --- | --- |
| collects anything personal, including email addresses and visitor logs | a privacy policy, which California requires of commercial sites whatever their size | [Cal. Bus. & Prof. Code 22575](https://law.justia.com/codes/california/code-bpc/division-8/chapter-22/section-22575/) |
| is a large business, or lives on selling data | California's wider privacy rights | [CCPA thresholds](https://cppa.ca.gov/faq.html) |
| is aimed at people in the EU or UK | the GDPR notice, a legal basis for each use, a local representative, and consent before cookies that are not essential | [GDPR article 13, UK text](https://www.legislation.gov.uk/eur/2016/679/article/13), which links to the EU's, [ICO on cookies](https://ico.org.uk/for-organisations/guide-to-pecr/guidance-on-the-use-of-cookies-and-similar-technologies/what-are-the-rules-on-cookies-and-similar-technologies) |
| could attract children under 13 | parental consent. "Not for under 13s" in the terms is not enough | [FTC on COPPA](https://ftc.gov/tips-advice/business-center/guidance/complying-coppa-frequently-asked-questions) |
| is in an app store | the store's own rules, and state laws on age signals, which are new and disputed in court | [Apple](https://developer.apple.com/app-store/review/guidelines/), [Google Play](https://support.google.com/googleplay/android-developer/answer/10144311) |
| has accounts | deleting the account and its data, from inside the app and from the web | [Apple 5.1.1](https://developer.apple.com/app-store/review/guidelines/), [Google Play](https://support.google.com/googleplay/android-developer/answer/13327111) |
| lets people post | content rules, reporting, blocking, a registered copyright agent, and removing intimate images within 48 hours | [DMCA agent](https://copyright.gov/dmca-directory/faq.html), [Take It Down Act](https://www.ftc.gov/business-guidance/resources/complying-take-it-down-act) |
| publishes facts about real people or organisations | defamation: a source for every claim, and a quick way to correct or remove it. Treat text AI wrote for the app as the owner's own words. Check the law where those people live: in some countries it is a crime, and truth alone is no defence | [EFF on defamation](https://www.eff.org/issues/bloggers/legal/liability/defamation), [an example outside the US](https://www.recordinglaw.com/world-laws/world-defamation-laws/philippines-defamation-laws/) |
| collects data from other websites | those sites' terms and robots.txt, and privacy law where the people live. Public data can still be protected | the sites themselves, [an example](https://www.bakermckenzie.com/en/insights/philippines-npc-tightens-rules-on-data-scraping) |
| publishes text or images made by AI | whether readers must be told, and that the owner may not hold copyright in them | [EU AI Act article 50](https://www.goodwinlaw.com/en/insights/publications/2026/08/alerts-technology-dpc-eu-ai-act-transparency-obligations-now-in-force), [US Copyright Office](https://copyright.gov/newsnet/2025/1060.html) |
| names charities, or helps people give to them | rules for fundraising platforms, and consent to use their names | [Cal. Gov. Code 12599.9](https://california.public.law/codes/government_code_section_12599.9) |
| shows text, images, logos, fonts, code or data made by others | permission or a licence for each, and the credit it asks for | the licence itself, and the source site's terms |
| takes money | clear prices and a refund policy. For subscriptions, consent before charging and cancelling online | [Cal. Bus. & Prof. Code 17602](https://california.public.law/codes/business_and_professions_code_section_17602) |
| sends promotional email | an opt-out and a postal address in every message | [FTC on CAN-SPAM](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business) |
| sends personal data to an AI service | saying so, and asking first | [Apple 5.1.2](https://developer.apple.com/app-store/review/guidelines/) |
| is open to the public | access for disabled people, through the UX standards. Whether its name is someone's trade mark, before a domain is bought | [ADA web guidance](https://www.ada.gov/resources/web-guidance), [USPTO on searching](https://www.uspto.gov/trademarks/basics/why-search-similar-trademarks) |

Say **see a lawyer before launch**, at the top of the review, if the app involves
children, health, money held for others, immigration or legal help, precise location,
biometrics, or accusations against anyone.

## Draft, once the app is built

A privacy policy that does not match the app is worse than a plain one, because
[the promise itself can be enforced](https://www.ftc.gov/system/files/documents/plain-language/pdf-0140_marketing-your-mobile-app.pdf).
So write from the running app and Bruno's data inventory, not from the plan.

Write only the documents the review calls for, in `.studio/legal/`. The app's own pages
show these files, so there is one copy to keep right.

- `privacy.md`: who runs the app and how to reach them, each kind of data, why it is
  collected, who receives it, how long it is kept, how to see, correct or delete it,
  whether others track visitors, how changes are announced, and the effective date.
- `terms.md`: what the app does and does not promise, who may use it, what is not
  allowed, who owns what, how either side can end it, limits on responsibility, how
  disputes are settled, how changes are announced, and a contact.
- Others as needed: content and copyright complaints, corrections, refunds, credits.

Rules for every document:

- Plain words and short sections. State only what is true of this app today.
- Write your own text. Another company's terms are its copyright and fit its business.
- Never invent a company name, address, registration or law. Mark what only the owner
  can supply as `[OWNER: legal name]`, and choices for a lawyer as `[LAWYER: ...]` with
  the options. Arbitration, liability limits and governing law are lawyer choices.
- Search the text already in the app for anything these documents contradict, such as "we
  keep nothing about you" or a promised reply time, and fix whichever is wrong.
- Do not claim to be "compliant", "secure" or "certified".
- Keep earlier versions. Changing how existing data is used needs people's agreement,
  not only a new policy.

A link in the footer may not bind anyone. Where people sign up or pay, put the notice
beside the button, easy to read, naming the button's own words: "By selecting Create
account, you agree to the Terms." Record which version each person accepted, and when.
[The Ninth Circuit keeps rejecting weaker designs](https://www.fenwick.com/insights/publications/ninth-circuit-reinforces-stricter-standards-for-online-user-agreements).

## Before the app goes public

The app is **not ready to publish** while any of these is true:

- a rule marked yes has no feature or document answering it
- a row is still unsure, or an `[OWNER: ...]` or `[LAWYER: ...]` mark remains, unless the
  owner has said to go ahead anyway and that is in `.studio/decisions.md`
- Vero has not checked that the pages open from every screen without signing in, that
  the app does what they say, and that deletion also reaches raw files, caches and logs

Raise protection that is not a document while there is still time to use it. These are
the owner's decisions:

- **Who stands behind the app.** Running it as an individual
  [leaves personal assets exposed](https://www.sba.gov/business-guide/launch-your-business/choose-business-structure).
  A company can reduce that, but may not cover what the owner personally wrote or did. If
  several apps share one name, settle which person or company answers for each.
- **Who owns what.** Compare the copyright name in the licence with the owner of the
  repository, the domain and the store account before planning a transfer.
- **Insurance.** Ask before the first publication, and ask whether a policy leaves out
  anything published before it started.
- **Address.** A home address on a public page is permanent.

Repeat the check when the app starts to collect, publish, charge for or send something
new, or opens in another country.
