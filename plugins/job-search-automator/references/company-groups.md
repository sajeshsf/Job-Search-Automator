# One resume per company, for very similar roles

An employer that receives two different resumes from the same person for nearly the same job gets a mixed message. So jobs at one company share **one common resume** only when the roles are very similar. Any other role at the same company keeps its own resume. The `tailor-resume` skill makes and reuses the shared resume.

## Which jobs belong together
1. **Same company:** compare names with the company part of the repost key (lowercase, without `Inc`, `LLC`, `Ltd` and the like, without punctuation). Count a clear division or brand of the same employer (`Acme Payments` and `Acme`) as the same company only if the JD says it is part of it.
2. **A real employer:** a staffing agency, recruiting firm or job board (it hires for clients, or the JD says "our client") is never grouped by its own name, because its jobs belong to different employers. If two of its JDs name the same client, group them under the client.
3. **Very similar roles:** close to the same job, such as one opening posted for two teams or two cities. All four must hold, judged from the full JDs, never from the titles alone:
   - the same discipline and product area (data engineering and data platform work are one discipline; data engineering and product design are two; engineering and program management are two)
   - the same track: managing people, or individual contributor
   - the same level, or one step apart when the duties are otherwise the same
   - nearly the same must-have requirements and main duties: at least about 80% of each JD's must-haves are also in the other, and a resume tailored to one would need only small wording changes for the other

   **When in doubt, don't group:** each job gets its own resume. Being at the same company, or in the same broad field, is never enough. In a group of three or more, every job must be very similar to every other.

A company can have more than one group, for example the same data platform manager job on two teams, sharing a resume, and a product design manager job with its own.

**The group's jobs** are the company's very similar rows in `Top jobs`, whether or not they are in the first `pipeline_n`. The **lead job** is the one ranked highest. A job with no very similar row in `Top jobs` and no application at that company is a group of one and gets a normal tailored resume.

## Which resume the group uses
Check in this order, reading `All jobs` (and only rows with a Final Resume link):
1. **Already applied there:** if a very similar job at the company has Status `Applied`, `Shortlisted` or `Rejected` and an Applied Date in the last 180 days, reuse the resume that was sent, unchanged. With several, take the latest Applied Date. The employer already has that version, so never make a new one, even if it scores a little lower on the new job.
2. **All open jobs in the group already link the same resume:** keep it. Nothing to do.
3. **A new job joins, or the group's jobs link different resumes, and none was applied to:** make one shared resume from all the group's JDs and link it from every job in the group. The older files stay in Drive. Do this once: afterwards rule 2 applies.

Re-read the group's rows just before writing links. If the user has applied to one meanwhile, follow rule 1 instead.

## Making the shared resume
- Read every JD in the group. Put first what they all ask for, then the lead job's own requirements, then important requirements only one of the others has. Leave out wording that suits one job and reads wrong for another.
- The title line and summary must be true for every job in the group. Never name one team, product or job title that only one of the JDs uses.
- The usual resume rules apply: master-CV lines only, nothing invented or merged, one full page or two full pages.
- **Fit check:** score the finished resume against each JD separately. If it scores below the master CV's own score for a job, change the selection of lines once and score again. If it is still below, that job isn't similar enough: take it out of the group and give it its own resume.

## Files and links
- Name the resume `<lead Job Ref><Company> - <Role>`, where `<Role>` is a short title that fits every job in the group, such as `Data Platform Manager`. Save it (PDF and Google Doc) in the lead job's day folder, with its one full Resume check on the lead job's Metadata page. If that name exists, add ` (v2)`, ` (v3)` and so on.
- Each job keeps its own JD Doc and Metadata page under its own Job Ref.
- In `All jobs`, write the same Final Resume link (H), Resume Doc (Y) and Resume Review (Z, the lead job's Metadata page) on every open job in the group, and each job's own Final Resume Fit Score (T). Cover letters are never shared: each `Resume+CL` job gets its own. Never change the links of a job already applied to: they record what was sent.
- When the user asks to change a shared resume, update the links on every open job that uses it.
