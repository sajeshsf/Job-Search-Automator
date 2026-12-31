# Daily task files

One Google Sheet per day, `<YYYY-MM-DD> Daily tracker`, in that day's Drive folder. The user finishes the list and ticks what is done.

## The file
- Tab `Today`: Done, #, Task type, Job Ref, Task, What to do, Value, Open, Resume, Cover letter, Message to copy, Min, Key. Row 1 is the header, with nothing above it. Key is hidden and identifies the row: the user sorts, so find a row by its Key right before writing.
- Tab `How am I doing`: effort against target and what comes back. Only in the current day's file.
- Tab `Activity log`: see the run rules.

## The tasks
- One task per activity, ordered by value and never grouped by type.
- Every message to a person has the one type `Message Connection`: recruiters, leaders, friends, referral requests, answers.
- `Open` goes to the place where the task is done: the person's LinkedIn page or an email for a message, the form for an application.
- A referral request holds the job link, the Drive link of the resume made for that job, and ends with the user's full name, phone number and email. Check that anyone with the link can open the resume. If not, tell the user, and never change the sharing.
- The wait for a referral starts when the user ticks the task or says so. Asked on one day, the friend has all of the next day, and the job shows up to apply to on the day after.
- {{messages_per_day}} messages to recruiters, {{applications_per_day}} applications, 1 new referral request and 2 CV items a day. Change a number after a week: up by a quarter when it was reached on 4 of 5 days, down when it was missed on 3 of 5.
- No optional tasks. A user who is done early takes the next day's.

**Value,** 0 to 100: how warm it is (referred 45, friend 35, company that shortlisted the user 30, recruiter 20, leader where the user applied 15, cold 10), plus fit (Total score / 80 x 30, or a recruiter's rating x 0.3), plus urgency (due in 2 days 15, in 4 days 10, new posting 5).

## The scripts
`build.py` makes a file, `ticks.py` lists what was ticked, `combine.py` joins several days for one upload. Their data, next to them or in `$JSA_HOME/daily-tracker/`:
- `state.json`: `targets` (`applications`, `waited_max`, `referrals`, `recruiter_notes`, `company_notes`, `cv`, `extra`), `project_start`, `timezone`, `signature` (name, phone, email, one per line), `cv_link`, `cv_done`, `history`, `referral_log`, `rejection_goal`.
- `daily.json`: `as_of`, `verdict` (4 or 5 honest sentences), `referred` and `closes` by Job Ref, `pin_people`, `job_notes`, `hold`, `job_refs`, `extra` (empty), and `todo`, the tasks written by hand: `key`, `type`, `task`, `how`, `open`, `min`, `value` or `warm`, `jobs`, `msg`, `from`, `due`.
- `cv_queue.json`: CV improvements, each with `id`, `task`, `how`, `min`, `value`.
- `plan.json`: written by `build.py`. It keeps who is planned on which day, so nobody shows up twice.

## Week ahead (Fridays)
1. Export Jobs and Networking. For each missing day, in order: `build.py <day> jobs.xlsx networking.xlsx networking.xlsx out/<day>.xlsx now=<today>`, with `apps=0` from the fourth day on.
2. Upload each as `<day> Daily tracker` into its day folder. Search first, and never make a second one for a day. Apply `out/<day>.requests.json`, with the real tab ids in place of TODAY and SCORE.
3. Add the ids to `workflow/days.json`, and save the data files.

## Morning update
1. Read the run records, and tell each owner what is missing. Copy waiting log rows into the right day.
2. Export yesterday's file **and the next days' files**, because the user may work ahead, and run `ticks.py` on each. Write only what isn't recorded yet, with the day it was done: an application (Status, Applied Date, follow-up in 7 days), a referral request (Stage, Next follow-up two days later), a message (Status Sent, date). A task without a tick isn't proof that it is undone: believe the sheets and confirmation emails too.
3. Update `daily.json` with the inbox news and what still waits for the user.
4. Export Jobs and Networking again, then build today's file with `prev=<yesterday's file>` and `own=<today's file>`, so that ticked rows stay ticked.
5. Put the new tab into the existing file, so its link and log stay the same. Check for ticks made in the meantime right before deleting the old tab.
6. Do the same for the next two days when their list changed.
7. Read today's file back, then post the short morning message.
