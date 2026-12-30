# Matching, status and labels

## Matching an email to an applied row
1. **Company:** normalize as the repost key of `All jobs` does (lowercase, drop `inc`, `llc`, `ltd`, `corp` and the like, drop punctuation). Compare with the sender's display name, the sender's domain (`acme.com`, or the subdomain in `acme.greenhouse.io`, `acme.wd5.myworkdayjobs.com`), the subject and the signature.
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

- Move down this table only, never up (`Pending` and `Resume-Ready` count as before `Applied`; `Referral asked …` and `Referred …` in Stage count as blank).
- `Rejected` may replace `Applied` and `Shortlisted`, but not Stage `Offer`: then leave the Status and tell the user.
- Never change a Status that is `Rejected` or `Expired` (the user withdrew or lost interest). Still update Last Update Date and Email for that row.

**A referral email** ("you've been referred", "we received your name as a referral from …") names a job the user hasn't applied to yet: it isn't a confirmation. On that open job set Stage `Referred <email date>`, Next follow-up the same day, Last Update Date and Email, and leave the Status (`${CLAUDE_PLUGIN_ROOT}/references/referrals.md`). List it first in the report, because the user has to apply through the link in that email. It gets no label.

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
