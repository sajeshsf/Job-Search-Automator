# Weekly report layout

## Doc
Title: `Weekly job search review – <YYYY-MM-DD>`

1. **Strategy check** (first, up to 6 lines; see `strategy-check.md`): the verdict in bold, the signals that led to it with their figures, and the one or two changes to make first.
2. **The week in numbers** (3 or 4 lines, starting with `Week <N> of your search` when `start_date` is set): cards swept, jobs deep-scored, average CV fit, and the best match (title, company, Total score).
3. **Top missing skills and keywords:** a table of the top 10, with columns Skill or keyword, Jobs that asked for it (count and %), Typical wording from the JDs, and Type. Type is one of:
   - **Not in CV:** the CV shows no sign of it. Suggest how to close the gap (a course, certification, side project or stretch assignment), only for the top 3.
   - **In CV, too faint:** the CV describes related work but not in the JD's words. Point to the CV line and the wording the JDs use.
   - **Ask:** the CV might cover it, but it isn't clear. Ask the user.
4. **Project and domain areas:** up to 5 recurring project types or domains from the gaps, each with a count and one line on why it matters for the target roles.
5. **Expertise to show more clearly:** up to 5 strengths the CV already shows that the JDs reward, each with the CV line and the JD wording to mirror. Only facts already in the CV.
6. **What the scores say:** the weakest sub-score on average and what that usually means (for example, low language match means the CV's words don't match the postings). Also cover patterns by seniority, title and location.
7. **Search performance:** a table with columns Search, Cards read, Deep-scored, Avg fit, and In daily top lists.
8. **Rejections** (up to half a page; from `rejection-reasons`): how many this week and in total, out of how many applications; the reasons employers stated, quoted; then the likely reasons, each marked `Likely, not stated`, with its count. With no rejections, one line.
9. **Market trends** (about half a page; from `market-trends`):
   - **In your data:** a short table, This week | 4 weeks before | Change, for postings per search, average fit, the 3 keywords rising most in the JDs, remote share, the share blocked by work authorization, and the share where the posting or the company's record shows sponsorship.
   - **In the market:** 3 to 5 bullets, one per topic (demand for the role, skills, immigration and sponsorship, remote and location), each with what it means for this user and a source with its date.
10. **Search strategy for next week:** 3 to 5 numbered, specific changes, each with the data behind it. Say which Settings row or scoring input changes. For example: "Add a 'Director, Embedded Software' search row: the 6 director-level jobs this week averaged 78 against 64 overall." or "Add 'edge AI' to the domain words: it appeared in 9 of 40 JDs, up from 2 of 35, and job-market reports name it a growing skill (source, date)."
11. **Questions for you:** anything marked Ask, plus any strategy change that needs the user's call.

## Weekly tab
Header: `Week ending | Jobs analysed | Avg fit | Top missing skill | Top suggested change | Report | Market note | Strategy | Project week`

**Project week**, only when `start_date` is set in Settings: the number of the week the review covers, counted from the week that holds `start_date`. Take the Monday on or before `start_date` and the Monday on or before the week-ending date; the number is the days between them divided by 7, plus 1. For example, with `start_date` 2025-06-04 (a Wednesday), the review of Friday 2025-06-06 is week 1 and that of 2025-06-13 is week 2. Without `start_date`, leave the cell blank.

## Rules
- Use counts and percentages from the week's rows. Never estimate without data. A total over the whole search counts from `start_date`, when it is set.
- Group near-duplicate keywords before counting.
- Leave out any job marked JD unavailable from the skill counts.
- Never suggest adding a skill, title or project to the CV that the CV doesn't support.
- Keep own-data trends and outside market trends apart, and never pass a web claim off as a count from the user's data.
- Tie every suggested change to a figure or a cited source, name the Settings row it changes (`search`, `locations`, `work_mode`, or the point settings, whose sum stays 100), and leave the decision to the user.
- When several jobs are blocked by work authorization, say what share, and how many `Top jobs` are at companies that sponsor.
