---
name: "log-application"
description: "Records what the user reports: applied, closed posting, not interested, someone they know there. Use for \"I applied to Acme\", \"the Acme job is closed\" or \"skip this one\". Never applies."
---

# Log Application

Keep the job record true when the user tells what happened. Follow `${CLAUDE_PLUGIN_ROOT}/references/job-record.md`. In a sheet, also `${CLAUDE_PLUGIN_ROOT}/references/job-rows.md`, and `${CLAUDE_PLUGIN_ROOT}/references/drive-layout.md` for a Job Ref.

## When the user reports something
Find each job by Job Ref, link, or company and title. If two open jobs fit, ask which one. Several reports in one message are handled together.
- **"I applied to X":** Status `Applied`, Applied Date today (or the date they give), Next follow-up 7 days later. Leave a row alone that is already `Applied`, `Shortlisted` or `Rejected`. A job that isn't listed becomes a new row, as `job-rows.md` says for an application made elsewhere. If the job has no Job Ref, give it one.
- **"X is closed":** as `job-rows.md` says under Closing a job.
- **"Not interested in X":** Status `Expired`, Reason `Not interested`.
- **"I know someone there":** add the company and person to the `Connections` tab and mark that company's open jobs, as `${CLAUDE_PLUGIN_ROOT}/references/referrals.md` says. The same for a LinkedIn connections export they upload.
- **"I asked <person> for a referral"** or **"<person> referred me":** Stage and Next follow-up as `referrals.md` says: `Referral asked <date>` and two days later (one full day for the friend to answer), or `Referred <date>` and that day.
- **"Write the note to <person>"** for a referral: write it as "The note to the friend" in `referrals.md` says, always with the job link and the Drive link of the resume for that job. Leave Stage blank until the user says it was sent.
- **Anything they say about the job:** add it to Notes in their words, after what is there.
- **"I messaged <person>":** if the person is in `People at companies` or `Recruiters` of the `Networking` sheet, update their Status and Date sent, and nothing else.

**The log:** if the job has a Metadata page, add a line for each of these events, with the date it happened, to its Activity log (`${CLAUDE_PLUGIN_ROOT}/references/job-metadata.md`).

Record only what they said. Without a sheet, answer with the record as a table row (Company, Title, Status, Applied Date, Next follow-up, Job link, Notes), and add it to the table already in the chat.

## Catching up (in a run)
The user also edits the sheet by hand. When a run starts this skill with nothing to report, look through `All jobs`:
- **An applied Status with a blank Applied Date:** Applied Date today, Next follow-up 7 days later, and a Job Ref if it has none.
- **`Expired` with a blank Expired on:** Expired on today, and Reason `Not interested` if blank.
- **A status in other words:** change `New` to `Pending`, `Resume ready` to `Resume-Ready`, `Interview`, `Assessment` or `Offer` to `Shortlisted` with that word in Stage, `Received` to `Applied` with Stage `Received`, `Not interested` or `Withdrawn` to `Expired` with that word in Reason. Leave anything you can't place, and name it.

Add each of these to the job's Activity log too, when it has a Metadata page.

## Reply
One or two lines: what was recorded, and the next job to apply to with its link when `Top jobs` has one. This skill never submits anything.
