# Email rules for the inbox sweep

## Searches
`<date>` is the window start as `YYYY/MM/DD`. Both searches leave out sent mail, chats, spam and trash.

**1. Hiring systems and keywords**
```
after:<date> -in:sent -in:chats {from:greenhouse.io from:greenhouse-mail.io from:lever.co from:hire.lever.co from:myworkday.com from:myworkdayjobs.com from:ashbyhq.com from:icims.com from:smartrecruiters.com from:jobvite.com from:workablemail.com from:workable.com from:taleo.net from:successfactors.com from:oraclecloud.com from:bamboohr.com from:breezy.hr from:recruitee.com from:teamtailor.com from:rippling.com from:dover.com from:gem.com from:jobs-noreply@linkedin.com from:inmail-hit-reply@linkedin.com from:hit-reply@linkedin.com from:messages-noreply@linkedin.com subject:application subject:applying subject:applied subject:interview subject:candidacy subject:"next steps" subject:assessment subject:"coding challenge" subject:offer subject:"your application" subject:"your interest"}
```

**2. Companies applied to**
From the applied rows of `All jobs`, the companies of rows with Applied Date (AC) in the last 90 days and Status not `Rejected`, in groups of at most 15:
```
after:<date> -in:sent -in:chats {"Acme" "Beta Robotics" ...}
```
Use each company's short name (drop `Inc`, `LLC` and the like). Skip names shorter than 4 letters and names that are everyday words (such as `Box` or `Square`): those match through search 1 only.

## Ignore
Job alerts and recommendations (`jobalerts-noreply@linkedin.com`, `jobs-listings@linkedin.com`, "jobs you may be interested in", "new jobs for you"), newsletters, webinars, marketing from hiring systems, account and password emails, and mail with no link to a specific application or role.

## Types
Read the subject and body. Pick the first that fits:

| Type | Typical wording |
|---|---|
| `Offer` | "pleased to offer", "offer letter", "compensation package", "verbal offer" |
| `Rejected` | "not moving forward", "decided to pursue other candidates", "position has been filled", "unfortunately", "will not be progressing", "keep your resume on file" with no next step |
| `Interview` | "schedule", "interview", "phone screen", "speak with you", "availability", a calendar invite or scheduling link (Calendly, GoodTime, ModernLoop) |
| `Assessment` | "assessment", "coding challenge", "take-home", "HackerRank", "CodeSignal", "Codility", "questionnaire" |
| `Details asked` | the employer or its recruiter comes back about this application with a question: "could you share", "salary expectations", "work authorization", "a few questions", "additional information", "please complete this form" from a person or for this role, or says they want to refer or consider the user further |
| `Received` | "thank you for applying", "we received your application", "your application was sent to", "application confirmation" |
| `Recruiter outreach` | a recruiter writing about a role the user didn't apply to (no matching row, no confirmation) |

**LinkedIn rejections:** an email from `jobs-noreply@linkedin.com` with the subject "Your application to <role> at <company>" may show no rejection wording in its plain text, only "Your update from <company>". It is `Rejected` if its links contain `email_jobs_application_rejected`, or if the opened email says the company isn't moving forward. The subject alone isn't enough: "don't forget to complete your application to ..." is a reminder, so `Ignore` it.

"Unfortunately" alone doesn't make an email `Rejected`: a recruiter who asks a question or offers a call first is `Details asked`, `Interview` or `Recruiter outreach`. A role that was paused, cancelled or filled is `Rejected`.

An email that mixes a rejection with "other roles that may fit" is `Rejected`. An interview email that is only a reminder of a time already set doesn't change Status; still record it in Last Update Date.

## Matching an email to an applied row
1. **Company:** normalize as the scan's repost key does (lowercase, drop `inc`, `llc`, `ltd`, `corp` and the like, drop punctuation). Compare with the sender's display name, the sender's domain (`acme.com`, or the subdomain in `acme.greenhouse.io`, `acme.wd5.myworkdayjobs.com`), the subject and the signature.
2. **Role:** if several rows share the company, compare the role named in the email with each row's title (lowercase, words in common). Pick the clear best. A requisition ID that appears in the row's job link also decides it.
3. **LinkedIn confirmations** ("Your application was sent to Acme") name the company and role in the subject and body; match them the same way.
4. No row at that company: a new row for `Received` and later types (see the skill), nothing for `Recruiter outreach`.

## Status ladder
| Email type | Status (E) | Stage (AO) |
|---|---|---|
| none yet | `Applied` | blank |
| `Received` | `Applied` | `Received` |
| `Details asked` | `Shortlisted` | `Details asked` |
| `Assessment` | `Shortlisted` | `Assessment` |
| `Interview` | `Shortlisted` | `Interview` |
| `Offer` | `Shortlisted` | `Offer` |
| `Rejected` | `Rejected` | leave it: it shows how far the application got |

- Move down this table only, never up (`Pending` and `Resume-Ready` count as before `Applied`; `Referral` in Stage counts as blank).
- `Rejected` may replace `Applied` and `Shortlisted`, but not Stage `Offer`: then leave the Status and tell the user.
- Never change a Status that is `Rejected` or `Expired` (the user withdrew or lost interest). Still update Last Update Date and Email for that row.

## Next follow-up (All jobs column AD)
| Type | Next follow-up |
|---|---|
| `Received` | Applied Date + 7 days, if blank |
| `Details asked` | email date + 1 day |
| `Assessment` | the deadline in the email, else email date + 3 days |
| `Interview` | the interview date if given, else email date + 2 days |
| `Offer` | the response deadline if given, else email date + 2 days |
| `Rejected` | clear it |

Leave a follow-up date the user typed in the future unless the new one is sooner.

## Labeling emails
A `Recruiter outreach` email about a job the user didn't apply to gets no label: nobody came back to an application.

Label only emails sorted as `Received` (applied label), `Details asked`, `Assessment`, `Interview` or `Offer` (shortlisted label), or `Rejected` (rejection label) after reading them, never straight from search results. A `Received` email confirms that an application was sent. Reminders to finish an application, "keep track of your application" links, surveys and account or talent-community welcomes aren't confirmations: `Ignore` them. In a thread with several messages, sort and label each one.
- **Gmail connector:** list the labels, create the label if it's missing, then add it to the **message**, not its thread. Some employers put several applications in one thread, and a thread label would also mark the others.
- **Gmail page:** open the email, click the **Labels** icon in the toolbar above it, tick the label (or type its name and choose **Create new**), and click **Apply**. Check that the label shows next to the subject. The page labels the whole conversation, which is fine, and a conversation that holds several kinds gets each label. Never click **Move to**, **Archive** or **Delete**, next to it.
- Leave the email where it is, in the inbox, with its other labels. Skip one that already has the label.

## Draft replies
Short, polite, plain text, in the thread. Use the recruiter's first name if the email shows it. Never invent facts, availability, salary figures or experience.

**Interview request:**
```
Hi <first name>,

Thank you for reaching out about the <role> role at <company>. I'd be glad to speak with you.

I'm available at the following times (<time zone>):
[ADD 2-3 TIMES THAT WORK FOR YOU]

Please let me know what suits you best, or feel free to send a scheduling link.

Best regards,
<user's name>
```
If the email gives a scheduling link instead of asking for times, don't draft: list the link for the user.

**Details asked:** answer only what the CV or Settings answer; put `[ADD: <what they asked>]` for the rest.
```
Hi <first name>,

Thank you for getting back to me about the <role> role at <company>. Here are the details you asked for:

<one line per question>

Please let me know if you need anything else.

Best regards,
<user's name>
```

**Recruiter outreach:**
```
Hi <first name>,

Thank you for thinking of me for the <role> role. I'd be happy to learn more. Could you share the job description, the location and work arrangement, and the expected compensation range?

[ADD A LINE ON YOUR WORK AUTHORIZATION OR AVAILABILITY IF YOU WISH]

Best regards,
<user's name>
```

## Drafting through the Gmail page
Open the thread, click **Reply** under the last message, type the draft into the reply box, and wait until Gmail shows "Draft saved". Then leave the thread (go back to the inbox): Gmail keeps the draft. Never click **Send**, never press Ctrl+Enter or Cmd+Enter, and never click the trash icon in the reply box, which discards the draft. Afterwards, check that the thread shows "Draft".
