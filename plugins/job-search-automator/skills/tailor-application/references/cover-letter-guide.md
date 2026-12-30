# Cover letter guide

Write a cover letter when the user asks for one, and in the pipeline for a job whose Apply type is `Resume+CL` (its form asks for a letter or has a place for one). For a job in `All jobs`, write its link in Final CL link (I) and its score in Final CL Fit Score (U). Follow the template below exactly: the same blocks, in the same order, with the four body paragraphs doing exactly the jobs described. Fill every field from the sources named here. Never leave a bracketed placeholder in the letter: a field that can't be filled from a real source is left out, as each rule says.

## The template

```
[YOUR FULL NAME]
[City, State] | [Phone Number] | [Email Address] | [LinkedIn / GitHub URL]

[Date]

[Hiring Manager's Name]
[Hiring Manager's Title]
[Company Name]
[Company Street Address]
[City, State, Zip Code]

Dear [Mr./Ms./Dr. Last Name or Hiring Manager]:

Paragraph 1 (The Hook & Logistics)
Paragraph 2 (Core Technical/Functional Fit)
Paragraph 3 (Team & Culture Fit / Transferable Value)
Paragraph 4 (The Close)

Sincerely,

[Your Full Name]
```

## Filling the fields

**Header** (from the master CV's contact block, as written there):
- Full name: as in the resume header.
- Contact line: City, State | Phone | Email | LinkedIn or GitHub URL, joined with ` | `. Drop any field the CV doesn't have, along with its separator. If the CV has both LinkedIn and GitHub, use the one that fits the role better (GitHub for hands-on engineering roles, LinkedIn otherwise).

**Date:** today's date in the user's time zone, written out: `December 10, 2026`.

**Recipient block:**
- Hiring manager's name and title: only when the JD names them, or LinkedIn's "Meet the hiring team" box on the posting shows them, or the user gives them. A recruiter shown there is not the hiring manager: use them only if the posting says they are hiring for the role. If no name is found, write the single line `Hiring Manager` in place of both lines.
- Company name: as the posting writes it.
- Street address and zip code: only when the posting or the user gives them. Never look one up and guess which office it is.
- Last line: `City, State Zip` when the address is known. Otherwise just the job's `City, State` from the posting. For a remote job with no address, leave the line out.

**Salutation** (never guess a title from a name):
- `Dear Dr. <Last Name>:` only when the posting or LinkedIn shows the person holds a doctorate.
- `Dear Mr. <Last Name>:` or `Dear Ms. <Last Name>:` only when the user gives that form.
- `Dear <First Name> <Last Name>:` when the full name is known but not the title.
- `Dear Hiring Manager:` otherwise.
- End the salutation with a colon.

**Closing:** `Sincerely,`, a blank line, then the full name as in the header.

## The four paragraphs

1. **The Hook & Logistics.** State the exact role title as posted, the job ID or reference code if the posting has one, and where the user found the opening (LinkedIn for jobs from the daily scan; otherwise what the user said, or leave the source out). Name an internal referral only if the user gives one. Briefly introduce the user's current role and background, taken from the CV. Say clearly why they are drawn to this company and team, using what the user said or what the JD itself says about the team, product or mission.
2. **Core Technical/Functional Fit.** Pick 1 or 2 concrete projects or accomplishments from the CV that directly address a problem or mandate named in the JD. Echo the JD's phrasing for that problem. Tell the "how" (approach, decisions, scope) and the measurable result, using only the metrics the CV gives. Don't list duties or repeat resume bullets word for word.
3. **Team & Culture Fit / Transferable Value.** Connect broader strengths the CV shows (for example cross-functional leadership, problem-solving, or domain expertise) to the company's current goals or products as the JD describes them. If the user is changing role or industry, bridge that gap here in one or two sentences, by naming the closest real experience. Never imply experience the CV doesn't show.
4. **The Close.** Reiterate enthusiasm for contributing to the company by name, say the user welcomes the chance to discuss their background in an interview, and thank the reader for their time and consideration.

## Rules
- **Never invent anything.** Every claim about the user comes from the master CV, the tailored resume, or a fact the user confirmed in this conversation. Every claim about the company comes from the JD, the posting page, or the user. No made-up company news, products or values.
- One page: about 250 to 400 words in the body. Plain, confident, specific. No clichés or filler ("I am writing to express my interest", "passionate", "team player", "hit the ground running").
- Match the seniority of the role: a Director letter talks about mandate and outcomes, not task lists.
- Don't mention salary, notice period or visa status unless the user asks.

## Scoring
Check the facts and score the letter as `cover-letter-scoring.md` describes, and revise it if needed, before saving. After saving, check that the PDF is one page and correct the score if that changed.

## Saving
Save the letter as a Google Doc (the editable source) and a PDF, with the same steps as the resume in `resume-layout.md`, sections 2 and 3 (connectors, or only the browser), but with the HTML below: Times New Roman 11 pt, 1 inch margins (72 pt on every side). Instead of the resume's length rule, check that the exported PDF is one page; if it runs over, shorten paragraphs 2 and 3 and export again. Escape `&`, `<` and `>`. Leave out the paragraphs for any recipient line that the rules above drop.

```html
<html><head><meta charset="utf-8"><style>
body{font-family:"Times New Roman",Times,serif;font-size:11pt;color:#000;line-height:1.0}
p{margin:0}
p.name{font-size:14pt;font-weight:bold}
p.gap{margin:0 0 11pt 0}
p.body{margin:0 0 11pt 0;text-align:left}
</style></head><body>
<p class="name">FULL NAME</p>
<p class="gap">City, State | Phone | Email | linkedin.com/in/handle</p>
<p class="gap">December 10, 2026</p>
<p>Hiring Manager's Name</p>
<p>Hiring Manager's Title</p>
<p>Company Name</p>
<p>Company Street Address</p>
<p class="gap">City, State Zip</p>
<p class="gap">Dear Hiring Manager:</p>
<p class="body">Paragraph 1.</p>
<p class="body">Paragraph 2.</p>
<p class="body">Paragraph 3.</p>
<p class="body">Paragraph 4.</p>
<p class="gap">Sincerely,</p>
<p>Full Name</p>
</body></html>
```

The last paragraph before each gap carries the `gap` class, so if a recipient line is dropped, move `gap` to the line now above the blank.

Name and folder:
- For a job in a day's top list (it has a Job Ref): `<Job Ref><Company> - <Role> - Cover letter`, in that day's folder next to its resume.
- Otherwise: `<Company> - <Role> - Cover letter`, in `Job Search Automator/Applications/`.
- Never overwrite: if the name exists, append ` (v2)`, ` (v3)`, and so on.
