# Resume layout and PDF

Every tailored resume follows the **MIT CAPD resume format** and is saved twice in the same folder:
- a **Google Doc** (`<name>`): the editable source. Edits the user asks for in chat go here.
- a **PDF** (`<name>.pdf`): the presentable copy the user reviews and uploads. Links in sheets point to the PDF.

The template below was checked through Google Docs' HTML import and PDF export.

## The format (MIT CAPD)
- Name in bold capitals, centred at the top; one centred contact line under it (city and region, phone, email, LinkedIn), only details the master CV has.
- Under the contact line, with **no heading**: the bold target title line, then the 3–4 line summary paragraph. Never add a `Summary` heading; the opening lines are obviously the summary.
- Section headings in bold capitals with a thin rule under them. Sections in order of importance to this employer: for experienced candidates usually Experience, Education, Skills; put Education first only when it is the strongest qualification for this JD.
- Each role: **Organization** on the left with city and region on the right; *Title* in italics on the left with dates on the right. Then bullets that start with an action verb (present tense for the current role, past tense otherwise), quantified where the master CV gives numbers, no first-person pronouns.
- Spell out institution names. One date format throughout, such as `Mar 2021 – Present`.
- **One block per employer, never an empty role.** Several titles held in a row at the same employer go in one block: the most senior title with the progression in brackets, such as `Intern to Engineering Manager – Platform` (keep it short enough to fit on one line beside the dates), and the summed timeline from the first start to the last end date. Start the combined title from the earliest title the master CV gives (an internship counts). If the master CV states how fast the promotions came, that line leads the block, because career velocity is a strong signal. Every block has at least one bullet. Each bullet still comes from exactly one source line of that employer: never merge bullets, projects or different employers.
- Times New Roman 10.5 pt (never below 10 pt), margins 0.6 to 0.7 inch, no underlining, no colours, no photos or icons.

## Length: one full page, or two full pages
- **Exactly one full page or two full pages, never a page that stops part way.** A page is full when its text reaches the bottom margin, or ends no more than about 3 lines above it (90% or more of the page used).
- **About 500 words per page** (450 to 550), counted on the exported PDF. Below that, add the next most relevant master-CV lines; above it, drop the least relevant.
- **At most 2 pages.**
- If the resume runs onto a second page, fill page 2 to the bottom with the next most relevant master-CV lines. If the master CV doesn't have enough relevant lines to fill it, cut back to **one full page**: drop the lines the coach ranked least relevant to this JD.
- Two pages suit candidates with 10+ years of experience or an advanced degree, as CAPD advises. Otherwise aim for one.
- Fine-tune the last few lines with spacing inside the layout's limits (font 10 to 10.5 pt, margins 0.6 to 0.7 inch, space between sections), never with content.
- Fill space only with more of the master CV's own lines, chosen by relevance. **Never invent, pad or stretch content to reach a length.**

## 1. Write the resume as HTML
Fill this template with the copywriter's lines. Write the headings and the name in capitals yourself (Docs ignores `text-transform`). Repeat the `table` + `ul` block for each role, with a `gap` paragraph between roles. For Education use the two-row table only. The two-column rows hold only the organization, location, title and dates, so ATS parsers still read them in order. Escape `&`, `<` and `>` in the text.

```html
<html><head><meta charset="utf-8"><style>
body{font-family:"Times New Roman",Times,serif;font-size:10.5pt;color:#000;line-height:1.0}
h1{font-family:"Times New Roman",Times,serif;font-size:16pt;text-align:center;margin:0;font-weight:bold}
p.contact{text-align:center;font-size:10.5pt;margin:0 0 6pt 0}
h2{font-family:"Times New Roman",Times,serif;font-size:10.5pt;font-weight:bold;color:#000;border-bottom:1px solid #000;margin:8pt 0 2pt 0;padding:0}
table{width:100%;border-collapse:collapse;margin:4pt 0 0 0}
td{padding:0;border:none;font-size:10.5pt;vertical-align:top}
td.r{text-align:right}
ul{margin:0;padding-left:16pt}
li{margin:0}
p{margin:0 0 2pt 0}
p.gap{font-size:4pt;margin:0;line-height:1}
</style></head><body>
<h1>FULL NAME</h1>
<p class="contact">City, ST &nbsp;•&nbsp; phone &nbsp;•&nbsp; email &nbsp;•&nbsp; linkedin.com/in/handle</p>
<p><b>Target Title Line | Two or Three Focus Areas</b></p>
<p>Three or four summary lines. No heading above them.</p>
<h2>EXPERIENCE</h2>
<table><tr><td><b>Organization</b></td><td class="r">City, ST</td></tr><tr><td><i>Title</i></td><td class="r">Mon YYYY – Present</td></tr></table>
<ul><li>Action verb, what, result.</li></ul>
<p class="gap">&nbsp;</p>
<table><tr><td><b>Organization</b></td><td class="r">City, ST</td></tr><tr><td><i>Title</i></td><td class="r">Mon YYYY – Mon YYYY</td></tr></table>
<ul><li>Action verb, what, result.</li></ul>
<h2>EDUCATION</h2>
<table><tr><td><b>Institution Name Spelled Out</b></td><td class="r">City, ST</td></tr><tr><td><i>Degree, Field</i></td><td class="r">Mon YYYY</td></tr></table>
<h2>SKILLS</h2>
<p><b>Group:</b> skill, skill, skill &nbsp; <b>Group:</b> skill, skill</p>
</body></html>
```

## 2. Create the Doc and the PDF (Google Drive and Docs connectors)
1. Upload the HTML into the target folder as a new file with content type `text/html`, so Drive converts it to a Google Doc with the given name.
2. Set the page margins with a Docs `updateDocumentStyle` request: top and bottom 43 pt, left and right 50 pt.
3. **Tighten the spacing** with one Docs `batchUpdate` (read the Doc first for the indexes). The HTML import adds space the template doesn't ask for:
   - Set `lineSpacing` 100 on every paragraph (Docs turns `line-height` into 110 to 115%). One `updateParagraphStyle` over the whole body range (index 1 to the body's last index minus 1) covers every paragraph, including those in tables.
   - Docs turns each heading's `border-bottom` into a separate `horizontalRule` element (in its own paragraph after the heading, or at the start of the next paragraph). Give each heading paragraph a bottom border instead (`borderBottom` 0.75 pt solid black, padding 1 pt, `spaceAbove` 8 pt, `spaceBelow` 2 pt), then delete each `horizontalRule` element. Where it sat in its own paragraph before a table, set that leftover empty paragraph to 1 pt text with no space above or below.
   Work from the highest index down so earlier deletes don't shift later ranges.
4. Export the Doc as `application/pdf`. If the exported file can't be uploaded from where it was saved, copy it into the working folder first. Check the font on the export (for example with `pdffonts`): the import occasionally ignores the stylesheet and sets the whole Doc in Arial. If so, trash that Doc, upload the same HTML again and redo step 3; don't patch the font with `weightedFontFamily`, which can drop bold.
5. **Length check** on the export (never on another renderer: Docs adds space after tables and headings, so other previews run short): count the pages, the words on each page, and if there are two, how much of page 2 is used (for example lines of text on page 2 against page 1, or where the last line sits). Apply the length rule above: each page must be full. If it fails, change the selection of lines (add the next most relevant master-CV lines, or drop the least relevant), rebuild the HTML, replace the Doc's content or create it again, and re-export. At most 3 rounds; then keep the closest version that is 2 pages or fewer, and say in the Resume Review how full the last page is.
6. Upload the final PDF into the same folder named `<name>.pdf`, content type `application/pdf`, with conversion to a Google type turned off. Trash only the intermediate Docs this run created.

## 3. Only the browser (Claude in Chrome)
Create the Google Doc through the page (`${CLAUDE_PLUGIN_ROOT}/references/running-in-chrome.md`) and style it in the same MIT CAPD format: Times New Roman 11 pt, name bold and centred, contact line centred, headings bold capitals with a bottom border (Format > Paragraph styles > Borders and shading), each role as a borderless 2-column table (organization and location, title and dates), bullets for achievements, File > Page setup margins 0.6 inch top and bottom, 0.7 inch left and right. Apply the same length rule, judged from the page view. A browser run can't save a PDF into Drive, so use the Doc's PDF export link as the PDF link: `https://docs.google.com/document/d/<id>/export?format=pdf`. Opening it downloads a fresh PDF of the Doc.

## 4. Changing a saved resume
When the user asks in chat to change a resume (by Job Ref, company or file name): edit its Google Doc, keep every hard rule of the tailor-application skill, then export a new PDF named `<name> (v2).pdf` (then `(v3)` and so on) in the same folder and update the resume links in the master `All jobs` tab to it, on every open job that uses that resume (a shared resume has several; leave a job already applied to as it is). Never delete the older PDF.
