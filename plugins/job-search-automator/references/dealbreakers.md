# Dealbreakers

What rules a job out for this user. Judge from the full posting, never from the title, the company or the search card alone. A dealbreaker needs a line you can quote. When the posting isn't clear, it isn't a dealbreaker: list it as a gap or a question.

Take the user's situation from the `work_authorization`, `locations`, `work_mode` and `relocation` settings, or from what they said in the chat. A blank setting means that check is off: say so once, never guess the answer.

Write each one first in Gaps in exactly the form given, cap the CV fit at 40 when the job has one, and keep the job out of `Top jobs` (Status `Deal-breaker`).

- **The user's own:** something they said they won't accept, or a dealbreaker in their profile: `Dealbreaker: <which>`.
- **Work authorization:** check the description's `flags` lines (the collector pulls every sponsorship, citizenship, US person, ITAR, export-control and clearance line from the full text, boilerplate included) against the `work_authorization` setting. If the user needs sponsorship and a line says no sponsorship, US citizens only, US person or ITAR, or a security clearance, write `Dealbreaker: work authorization (<quote>)` and cap the CV fit at 40. A line that only asks for authorization to work in the country is not a dealbreaker by itself.
- **Security clearance:** when the user needs sponsorship, a clearance the posting requires is a dealbreaker whatever the wording: an active one, "must be able to obtain", "eligible for", or a government background or suitability check needed for the job. Write `Dealbreaker: security clearance (<quote>)` and cap the CV fit at 40. "Preferred", "a plus" or "may be required" is a gap. Read the whole description for it, not only the `flags` lines, which can be cut off. "Safety clearance", "FDA clearance" and mechanical clearances mean something else.

## Location
After reading the JD, take the job's real place and work mode from the JD and LinkedIn's criteria, not only the card. It is a **location dealbreaker** if:
- it is hybrid or on-site, and its place is neither in `locations` nor a relocation place (with `relocation` `yes`, any place in the countries named in `locations`), or
- its work mode isn't in `work_mode` (for example on-site only, for a user who accepts only remote), or
- it is remote but only from a country the user can't work from.
Add `Dealbreaker: location (<place>, <mode>)` first in Gaps, cap the CV fit at 40 and keep the job out of `Top jobs`, the same as a work-authorization dealbreaker. If the place or mode isn't clear, it's not a dealbreaker.
