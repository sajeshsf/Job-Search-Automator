# Referrals: who the user knows, when they asked, when they stop waiting

A job at a company where the user knows someone is worth a request before a cold application. The friend gets one full day to answer, the day after the user asked, and then the user applies alone. Claude never sends the request.

## Who the user knows: the `Connections` tab of `Networking`
One row per company name, as job postings write it: `Company | Who to ask | LinkedIn profile | Notes`. Filled from a LinkedIn connections export the user uploads, from first-degree connections `find-contacts` sees, and from what the user says. Who to ask may be blank when the user knows someone but gave no name. A company that posts under several names gets a row for each. Never list anyone who isn't a connection or friend of the user, and never change a row the user typed. Create the tab (and the file, see `files.md`), with row 1 frozen, the first time there is something to put in it. Without the tab, nothing is marked from it.

## Marking jobs
For each open job (Status `Pre-score`, `Pending` or `Resume-Ready`) whose Company is in the tab, ignoring capitals and spaces at the ends, whose Apply type isn't `Referral` yet and whose Gaps don't say `Title not a match`:
1. If Apply type has a value, copy it to Was, so the user still knows how to apply once the wait is over. (If the job expires later, Was gets its Status as usual.)
2. Set Apply type to `Referral`.
3. If Connection is blank, write the LinkedIn profile, or else Who to ask.

Match the whole company name only: `Acme Bank` isn't `Acme`. A company with a similar name is another company. The Total score stays the same, except that a job that was `Resume Only` loses its `easy_apply_points`, because it is no longer a quick application. A marked job needs no other look-up.

## The note to the friend
Write one whenever the user asks for it, and whenever a task or list tells them to ask for a referral. Claude writes it; the user sends it.

- **Always in it:** the job's title and company, the job link, and the **Drive link of the resume made for that job** (Final Resume link, H). For a job that shares a resume with others, that shared one.
- **No resume for the job yet:** make it first (`tailor-resume`, then `resume-file`). When that can't be done now, use the user's master CV link (`cv_drive_link`) and say so to the user. With neither, write `[resume link]` in the note and ask the user for it. Never leave the link out silently.
- **The friend must be able to open it.** Check who the file is shared with when a tool shows it. If it is private, or can't be checked, tell the user to set it in Drive to "Anyone with the link: Viewer" before they send the note. Never change the sharing yourself: it makes the resume, with its phone number and email, readable by anyone who has the link.
- **It ends with the user's full name, phone number and email**, because referral forms ask for them. Take them from the setting `contact_signature`, or else from the top of the master CV. When one is missing in both, ask the user and never guess it. Leave them out of a connection request, which has no room for them.
- **Tell the user where to send it:** the friend's LinkedIn profile or email address (Connection, or the `Connections` tab), not only the job link.
- Short, friendly, easy to turn down, with only what the CV supports, in the user's own name.

> Hi Priya, hope you're doing well. I'm looking for my next role, and this one at Acme fits my background: Senior Data Manager, <job link>. Would you be comfortable referring me? I haven't applied yet, so your referral can go in first. My resume for it: <resume link>. No worries at all if it isn't possible.
>
> Thanks,
> Alex Example
> 555-0100 | alex@example.com

A LinkedIn connection request has room for 300 characters at most: leave out the pleasantries and the contact details, never the two links. If they don't fit, send it as a message instead.

## Asked, answered, over
| What happened | Stage | Next follow-up |
|---|---|---|
| Not asked yet | blank | blank |
| The user asked on a day | `Referral asked YYYY-MM-DD` | two days later: asked on the 3rd, the friend has all of the 4th, and the user applies alone from the 5th |
| The friend put the referral in, or an email from the employer says so | `Referred YYYY-MM-DD` | that day |

- **The wait starts only when the user says they reached out**, in chat or by ticking it in their task list, or when their own sent mail shows the request. A note written by a run or another tool is not proof: leave Stage and Next follow-up blank, and never guess a date. If they give no day, use the day they said it.
- **Until Next follow-up** the user waits: don't suggest applying.
- **From Next follow-up on**, with the job still open: suggest that the user applies alone. Leave Apply type as it is; Was says what kind of form to expect.
- **Referred:** suggest applying now, with the personal link from the employer's email, because a referral often counts only through it.
- When a job closes on or before Next follow-up, or the day after it, set Next follow-up to the day after asking, or to the closing day if that comes first, and suggest applying that evening.
- An open job's Status stays `Pending` or `Resume-Ready`: a referral is never a Status.
- One request per person at a time. Pick the best job there by Total score.
- Once the user applies, `Received` and the later stages replace the referral text.
