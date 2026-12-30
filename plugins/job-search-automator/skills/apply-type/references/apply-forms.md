# Apply types

The Apply type (F in `All jobs`) says what applying to a job takes, so the user can filter for it (values by Sam, 2026-12-30). It changes no ranking and no Job Ref; the only score it touches is the small `easy_apply_points` setting for `Resume Only`.

## The values
| Apply type | Meaning |
|---|---|
| `Resume Only` | Very quick: LinkedIn Easy Apply, or one form on one page without an account (Greenhouse, Lever, Ashby and the like). It can still ask questions |
| `Resume+CL` | As quick as `Resume Only`, and the form asks for a cover letter or has an optional place for one. A cover letter is then worth writing |
| `Referral` | A first-degree LinkedIn connection of the user works there (Connection, J, or the `Connections` tab), or the user says someone can refer them. It wins over every other value, because asking that person comes before applying |
| `Long` | An account and several pages: Workday, iCIMS and the like |
| `Company site` | The employer's own application system, such as Amazon's |
| blank | Not known yet. Never guess |

## Which system is which
| Apply type | Application systems |
|---|---|
| `Resume Only` or `Resume+CL` | LinkedIn Easy Apply, Greenhouse, Lever, Ashby, BambooHR, Teamtailor, Pinpoint |
| `Long` | Workday, iCIMS (also behind Jibe career sites), Taleo, SuccessFactors, Oracle Recruiting, UKG (UltiPro), ADP |
| `Company site` | Employers that built their own: Amazon (also AWS and Annapurna Labs), Apple, Google (not DeepMind), Meta, Microsoft, Tesla |
| blank | Everything else, such as SmartRecruiters, Workable, Paylocity, Paycor, Dayforce and Rippling: their forms vary by employer |

Judge by the system the link leads to, never by the company's size. Only the employers named in the `Company site` row go by name. Leave it blank when unsure, when two systems that disagree are listed for the job, or when the link can't be found.

**Resume Only or Resume+CL?** Greenhouse publishes its forms: `await FORMS.letter(link)` in `apply-forms.js` returns `Resume+CL` when the form has a place for a cover letter, else `Resume Only`. The collector does the same for postings it reads from a Greenhouse board. Lever, Ashby and LinkedIn don't publish theirs: use `Resume Only`, and `Resume+CL` when the posting asks for a cover letter or the user says the form has a place for one.

## When and how
Look a job up once, when it first enters `Top jobs` (it has no Job Ref yet), if its Apply type is blank. Jobs read from a Greenhouse, Lever or Ashby board are marked by the collector already. In this order, stopping at the first answer:

1. **A link already at hand:** the job link (G), and the `Read from:` link or Posting link of its row in `Job Postings`. `FORMS.of(link, company)` gives the type, or nothing for a link it doesn't know. The Apply type column of `Job Postings` keeps what was seen on the page: `Easy Apply` there means `Resume Only` here, and a plain `Company site` there only says the job isn't applied to on LinkedIn.
2. **freehire.me**, a public job search that names the application system. Load `apply-forms.js` (in a tab opened at `https://freehire.me`, or in Node) and run `await FORMS.find([{id, title, company, location}, ...])`, about 20 jobs per call. It returns `id|type|system|link` for each. It counts only the same company, title and place, and leaves the type empty when systems disagree. Read the site only through this search: its robots.txt closes the redirect links.
3. **One web search** for `"<title>" "<company>" careers`, only for the first `pipeline_n` jobs. Use a result only when it is the same company, title and place, and leads to a system in the table.

For a Greenhouse link found in any of these ways, finish with `FORMS.letter(link)`.

No LinkedIn requests for this, and never open or fill in an application form. A lookup that fails or finds nothing leaves the cell blank. Don't look the job up again.

**Referral:** set by the `find-contacts` skill when it finds a first-degree connection at the company, and whenever the user says they know someone there. It also marks every open job at a company in the `Connections` tab. The type it replaces goes in Was, and Stage and Next follow-up say when the user asked and when they apply alone: `${CLAUDE_PLUGIN_ROOT}/references/referrals.md`.

## Writing it
Follow `${CLAUDE_PLUGIN_ROOT}/references/job-rows.md`: find the row by Job ID right before writing, and write only Apply type (and, for a referral, Was and Connection).
- Never replace `Referral`, and never replace any value with blank.
- When LinkedIn's page shows Easy Apply, that makes the job `Resume Only`.
- A value the user changed stays as they set it.
