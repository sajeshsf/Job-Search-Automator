# Quick and long application forms

Some company-site applications are one page, others take an account and 5 to 10 pages. The Apply type (G in `All jobs`) says which, so the user can filter for it (Sam, 2026-12-25). It is a mark only: it changes no score, no ranking and no Job Ref (Sam's choice).

## The values
| Apply type | Meaning |
|---|---|
| `Easy Apply` | Applied to on LinkedIn |
| `Company site (quick)` | One form on one page, no account. It can still ask many questions: 9 to 24 on the boards checked |
| `Company site (long)` | An account, several pages, or both |
| `Company site` | On the company's site, and the form isn't known |
| blank | Not known at all |

## Which system is which
| Mark | Application systems |
|---|---|
| quick | Greenhouse, Lever, Ashby, BambooHR, Teamtailor, Pinpoint |
| long | Workday, iCIMS (also behind Jibe career sites), Taleo, SuccessFactors, Oracle Recruiting, UKG (UltiPro), ADP |
| none | Everything else, such as SmartRecruiters, Workable, Paylocity, Paycor, Dayforce, Rippling, and employers' own systems: their forms vary by employer |

Judge by the system the link leads to, never by the company's size or name. No mark when unsure, when two systems that disagree are listed for the job, or when the link can't be found.

## When and how
Mark a job once, when it first enters `Top jobs` (it has no Job Ref yet), if its Apply type is blank or plain `Company site`. Jobs read from a Greenhouse, Lever or Ashby board are marked by the collector already. Look in this order and stop at the first answer:

1. **A link already at hand:** the job link (E), and the `Read from:` link or Posting link of its row in `Job Postings`. `FORMS.of(link)` in `apply-forms.js` gives the mark, or nothing for a link it doesn't know.
2. **freehire.me**, a public job search that names the application system. Load `apply-forms.js` (in a tab opened at `https://freehire.me`, or in Node) and run `await FORMS.find([{id, title, company, location}, ...])`, about 20 jobs per call. It returns `id|mark|system|link` for each. It counts only the same company, title and place, and leaves the mark empty when systems disagree. Read the site only through this search: its robots.txt closes the redirect links.
3. **One web search** for `"<title>" "<company>" careers`, only for the first `pipeline_n` jobs. Use a result only when it is the same company, title and place, and leads to a system in the table.

No LinkedIn requests for this, and never open or fill in an application form. A lookup that fails or finds nothing leaves the cell as it was. Don't look the job up again.

## Writing it
Follow **Writing safely** in the scan skill's `references/sheet-and-notification.md`: find the row by Job ID right before writing, and write only G.
- Never change `Easy Apply`. When LinkedIn's page shows Easy Apply, that replaces a mark.
- Never replace a mark with plain `Company site`.
- A mark the user changed stays as they set it.
