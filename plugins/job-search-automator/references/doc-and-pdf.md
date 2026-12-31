# From HTML to a Google Doc and a PDF

For a resume or a letter: an editable Google Doc and the PDF the user sends. The HTML comes from the layout of the document being made.

**No Google Drive?** Give the user a file made with whatever the tool has: a Word file or a PDF from the same HTML, or the finished text in the chat, ready to paste. Say which one it is, and that its length was not checked if it wasn't.

## With the Google Drive and Docs connectors
1. Upload the HTML into the target folder as a new file with content type `text/html`, so Drive converts it to a Google Doc with the given name.
2. Set the page margins with a Docs `updateDocumentStyle` request: as the document's layout says (a resume: top and bottom 43 pt, left and right 50 pt; a letter: 72 pt on every side).
3. **Tighten the spacing** with one Docs `batchUpdate` (read the Doc first for the indexes). The HTML import adds space the template doesn't ask for:
   - Set `lineSpacing` 100 on every paragraph (Docs turns `line-height` into 110 to 115%). One `updateParagraphStyle` over the whole body range (index 1 to the body's last index minus 1) covers every paragraph, including those in tables.
   - Docs turns each heading's `border-bottom` into a separate `horizontalRule` element (in its own paragraph after the heading, or at the start of the next paragraph). Give each heading paragraph a bottom border instead (`borderBottom` 0.75 pt solid black, padding 1 pt, `spaceAbove` 8 pt, `spaceBelow` 2 pt), then delete each `horizontalRule` element. Where it sat in its own paragraph before a table, set that leftover empty paragraph to 1 pt text with no space above or below.
   Work from the highest index down so earlier deletes don't shift later ranges.
4. Export the Doc as `application/pdf`. If the exported file can't be uploaded from where it was saved, copy it into the working folder first. Check the font on the export (for example with `pdffonts`): the import occasionally ignores the stylesheet and sets the whole Doc in Arial. If so, trash that Doc, upload the same HTML again and redo step 3; don't patch the font with `weightedFontFamily`, which can drop bold.
5. **Length check** on the export, never on another renderer (Docs adds space after tables and headings, so other previews run short), against the length rule of the document being made. If it fails, change the text, rebuild the HTML, replace the Doc's content or create it again, and re-export, at most 3 rounds.
6. Upload the final PDF into the same folder named `<name>.pdf`, content type `application/pdf`, with conversion to a Google type turned off. Trash only the intermediate Docs this run created.

## Only the browser
Create the Google Doc through the page (in the target folder in Drive: New > Google Docs) and style it in the same MIT CAPD format: Times New Roman 11 pt, name bold and centred, contact line centred, headings bold capitals with a bottom border (Format > Paragraph styles > Borders and shading), each role as a borderless 2-column table (organization and location, title and dates), bullets for achievements, File > Page setup margins 0.6 inch top and bottom, 0.7 inch left and right. Apply the same length check, judged from the page view. A browser run can't save a PDF into Drive, so use the Doc's PDF export link as the PDF link: `https://docs.google.com/document/d/<id>/export?format=pdf`. Opening it downloads a fresh PDF of the Doc.
