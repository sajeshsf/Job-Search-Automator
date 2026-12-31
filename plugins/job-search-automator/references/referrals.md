# Referrals: who the user knows, when they asked, when they stop waiting

A job at a company where the user knows someone is worth a request before a cold application. The friend gets one full day to answer, the day after the user asked, and then the user applies alone (Sam, 2026-12-30). Claude never sends the request.

## Who the user knows: the `Connections` tab of `Networking`
One row per company name, as job postings write it: `Company | Who to ask | LinkedIn profile | Notes`. Filled from a LinkedIn connections export the user uploads, from first-degree connections `find-contacts` sees, and from what the user says. Who to ask may be blank when the user knows someone but gave no name. A company that posts under several names gets a row for each. Never list anyone who isn't a connection or friend of the user, and never change a row the user typed. Create the tab (and the file, see `files.md`), with row 1 frozen, the first time there is something to put in it. Without the tab, nothing is marked from it.

## Marking jobs
For each open job (Status `Pre-score`, `Pending` or `Resume-Ready`) whose Company is in the tab, ignoring capitals and spaces at the ends, whose Apply type isn't `Referral` yet and whose Gaps don't say `Title not a match`:
1. If Apply type has a value, copy it to Was, so the user still knows how to apply once the wait is over. (If the job expires later, Was gets its Status as usual.)
2. Set Apply type to `Referral`.
3. If Connection is blank, write the LinkedIn profile, or else Who to ask.

Match the whole company name only: `Acme Bank` isn't `Acme`. A company with a similar name is another company. The Total score stays the same, except that a job that was `Resume Only` loses its `easy_apply_points`, because it is no longer a quick application. A marked job needs no other look-up.

## Asked, answered, over
| What happened | Stage | Next follow-up |
|---|---|---|
| Not asked yet | blank | blank |
| The user asked on a day | `Referral asked YYYY-MM-DD` | two days later: asked on the 3rd, the friend has all of the 4th, and the user applies alone from the 5th |
| The friend put the referral in, or an email from the employer says so | `Referred YYYY-MM-DD` | that day |

- **The wait starts only when the user says they reached out**, in chat or by ticking it in their task list, or when their own sent mail shows the request (Sam, 2026-12-30). A note written by a run or another tool is not proof: leave Stage and Next follow-up blank, and never guess a date. If they give no day, use the day they said it.
- **Until Next follow-up** the user waits: don't suggest applying.
- **From Next follow-up on**, with the job still open: suggest that the user applies alone. Leave Apply type as it is; Was says what kind of form to expect.
- **Referred:** suggest applying now, with the personal link from the employer's email, because a referral often counts only through it.
- When a job closes on or before Next follow-up, or the day after it, set Next follow-up to the day after asking, or to the closing day if that comes first, and suggest applying that evening.
- An open job's Status stays `Pending` or `Resume-Ready`: a referral is never a Status.
- One request per person at a time. Pick the best job there by Total score.
- Once the user applies, `Received` and the later stages replace the referral text.
