# Plan: flag fake-looking postings

State: the open part of the old `find-jobs` item. This is a proposal: nothing is built before the maintainer says yes.

## What the user gets
A hint on postings that may not lead to a real job, before they spend an evening on the application.

## Proposal: one skill, `check-posting` (pack Score)
It looks at the saved posting and at rows already in the sheet, and makes no extra LinkedIn requests.

**Signs it can see:**
- The same company, title and place posted again and again over months.
- Open for a very long time.
- Not on the company's own careers page, when that page is public.
- No employer named, or "building a talent pool" or similar wording.
- Asks for money, bank details or an identity document, or for contact only through a private messenger. This is a likely scam and is named as such.

**What it writes:** `Check first: <signs>` at the start of Gaps, always with the signs, as a guess and never as a fact. One sign alone writes nothing, except the scam signs.

**What it doesn't do:** change the score, hide a job or mark it as a deal-breaker. The user decides.

## Build
`SKILL.md`, one reference file with the signs, its place in `job-record.md` (it writes Gaps), the recipe `recipe_night` after `save-postings`, `tools/packs.json` and READMEs.

## Done when
On 50 saved postings read by hand, at least 8 of 10 flags look right to the user.

## Questions for the maintainer
1. Only a hint, as proposed, or also points off?
2. Do you have examples of postings that felt fake to you?
