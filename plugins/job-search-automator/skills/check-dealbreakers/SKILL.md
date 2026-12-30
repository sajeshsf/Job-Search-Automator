---
name: "check-dealbreakers"
description: "Checks a job posting for things that rule the user out: visa, clearance, location, own limits. Use for \"can I apply to this with my visa?\" or \"any dealbreakers here?\"."
---

# Check Dealbreakers

Tell the user quickly whether a job is worth reading on, before any time goes into scoring or a resume.

Follow `${CLAUDE_PLUGIN_ROOT}/references/job-record.md`, and `${CLAUDE_PLUGIN_ROOT}/references/dealbreakers.md` for the rules. In a sheet, also `${CLAUDE_PLUGIN_ROOT}/references/config.md`, `${CLAUDE_PLUGIN_ROOT}/references/job-postings.md` for the saved text and `${CLAUDE_PLUGIN_ROOT}/references/job-rows.md` for writing.

## In a chat
Read the whole posting. Answer first with `Clear`, `Dealbreaker` or `Ask first`, then one line per rule that matters, each with the posting's own words. `Ask first` is for a posting that is silent or unclear on something that decides it for this user: give the question to ask the recruiter. If you don't know the user's work status or places, ask for both at once, then check.

## In a sheet
1. Take the open jobs with a saved posting that aren't scored yet, or those the user names.
2. **When `score-jobs` follows in the same run, stop here:** it applies the same rules while it reads each posting, and reading everything twice costs time for nothing.
3. Otherwise read each saved posting. For a job with a dealbreaker, write it first in Gaps, and set Status `Deal-breaker` if it still is `Pre-score` or `Pending`. If CV fit is above 40, lower it to 40. Leave every other job as it is, so scoring still picks it up.
4. Return the counts per kind, and name the jobs that would otherwise be near the top.

A dealbreaker is about this user and this posting. Never call a company off-limits from one posting.
