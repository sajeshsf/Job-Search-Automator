# Resume layout and PDF

Every tailored resume is saved twice in the same folder:
- a **Google Doc** (`<name>`): the editable source. Edits the user asks for in chat go here.
- a **PDF** (`<name>.pdf`): the presentable copy the user reviews and uploads. Links in sheets point to the PDF.

The layout below was checked through Google Docs' HTML import and PDF export: a clean, single-column, ATS-safe resume.

## 1. Write the resume as HTML
Fill this template with the copywriter's lines. Keep it single column, no tables, no images. Write the section headings in capitals yourself (Docs ignores `text-transform`). Repeat the `role` / `meta` / `ul` block for each role, and for Education use `role` and `meta` lines only. Escape `&`, `<` and `>` in the text.

```html
<html><head><meta charset="utf-8"><style>
body{font-family:Calibri,Arial,sans-serif;font-size:10.5pt;color:#222;line-height:1.15}
h1{font-family:Calibri,Arial,sans-serif;font-size:20pt;text-align:center;margin:0 0 2pt 0;color:#1F3864;font-weight:bold}
p.contact{text-align:center;font-size:9.5pt;margin:0 0 8pt 0;color:#444}
h2{font-family:Calibri,Arial,sans-serif;font-size:11pt;color:#1F3864;border-bottom:1px solid #1F3864;margin:10pt 0 3pt 0;padding-bottom:0;letter-spacing:1px}
p.role{margin:6pt 0 0 0;font-size:10.5pt}
p.meta{margin:0 0 2pt 0;font-size:9.5pt;color:#555;font-style:italic}
ul{margin:0;padding-left:14pt}
li{margin:0 0 1pt 0}
p{margin:0 0 4pt 0}
</style></head><body>
<h1>FULL NAME</h1>
<p class="contact">City, Region &nbsp;|&nbsp; email &nbsp;|&nbsp; phone &nbsp;|&nbsp; linkedin.com/in/handle</p>
<h2>SUMMARY</h2>
<p>Two or three lines.</p>
<h2>SKILLS</h2>
<p><b>Group:</b> skill, skill, skill &nbsp;·&nbsp; <b>Group:</b> skill, skill</p>
<h2>EXPERIENCE</h2>
<p class="role"><b>Company</b> — Title</p>
<p class="meta">Mon YYYY – Present &nbsp;|&nbsp; City, Region</p>
<ul><li>Achievement line.</li></ul>
<h2>EDUCATION</h2>
<p class="role"><b>School</b> — Degree</p>
</body></html>
```

Take the contact details only from the master CV. Leave out any the CV doesn't have.

## 2. Create the Doc and the PDF (Google Drive and Docs connectors)
1. Upload the HTML into the target folder as a new file with content type `text/html`, so Drive converts it to a Google Doc with the given name.
2. Set the page margins with a Docs `updateDocumentStyle` request: top and bottom 40 pt, left and right 50 pt.
3. Export the Doc as `application/pdf`. If the exported file can't be uploaded from where it was saved, copy it into the working folder first.
4. Upload the PDF into the same folder named `<name>.pdf`, content type `application/pdf`, with conversion to a Google type turned off.
5. Check the page count from the export: aim for 1 or 2 full pages. If it spills a few lines onto an extra page, tighten the wording (never the font size below 10 pt) and redo the Doc and PDF.

## 3. Only the browser (Claude in Chrome)
Create the Google Doc through the page (`${CLAUDE_PLUGIN_ROOT}/references/running-in-chrome.md`) and style it the same way: name in Title style centred, contact line centred and small, headings in capitals with Format > Paragraph styles > Heading 2, bullets for achievements, File > Page setup margins 0.55 inch top and bottom, 0.7 inch left and right. A browser run can't save a PDF into Drive, so use the Doc's PDF export link as the PDF link: `https://docs.google.com/document/d/<id>/export?format=pdf`. Opening it downloads a fresh PDF of the Doc.

## 4. Changing a saved resume
When the user asks in chat to change a resume (by Job Ref, company or file name): edit its Google Doc, keep every hard rule of the tailor-application skill, then export a new PDF named `<name> (v2).pdf` (then `(v3)` and so on) in the same folder and update the resume links in the day's sheet to it. Never delete the older PDF.
