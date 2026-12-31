#!/usr/bin/env python3
"""Job Search Automator — Pure-stdlib MIT CAPD Resume & Cover Letter Builder.

Builds clean, ATS-safe OOXML (.docx) documents matching `resume-layout.md` and
`cover-letter-guide.md` with zero external Python dependencies, and optionally
renders PDF previews via LibreOffice (`soffice --headless --convert-to pdf`).

Usage:
  python3 build_doc.py resume --input <resume.json> --docx <out.docx> [--pdf <out.pdf>]
  python3 build_doc.py cover-letter --input <letter.json> --docx <out.docx> [--pdf <out.pdf>]
  python3 build_doc.py self-test
"""

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

FONT = "Times New Roman"

CONTENT_TYPES = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
  <Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>
</Types>"""

RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
</Relationships>"""

DOC_RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>
</Relationships>"""

STYLES_XML = f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:docDefaults>
    <w:rPrDefault>
      <w:rPr>
        <w:rFonts w:ascii="{FONT}" w:hAnsi="{FONT}" w:cs="{FONT}"/>
        <w:color w:val="000000"/>
        <w:sz w:val="21"/>
        <w:szCs w:val="21"/>
      </w:rPr>
    </w:rPrDefault>
    <w:pPrDefault>
      <w:pPr>
        <w:spacing w:before="0" w:after="0" w:line="240" w:lineRule="auto"/>
      </w:pPr>
    </w:pPrDefault>
  </w:docDefaults>
</w:styles>"""


def rpr(size_hp=21, bold=False, italic=False):
    b = "<w:b/>" if bold else ""
    i = "<w:i/>" if italic else ""
    return (
        f'<w:rPr><w:rFonts w:ascii="{FONT}" w:hAnsi="{FONT}" w:cs="{FONT}"/>'
        f'{b}{i}<w:color w:val="000000"/>'
        f'<w:sz w:val="{size_hp}"/><w:szCs w:val="{size_hp}"/></w:rPr>'
    )


def run_xml(text, size_hp=21, bold=False, italic=False):
    return f'<w:r>{rpr(size_hp, bold, italic)}<w:t xml:space="preserve">{escape(str(text))}</w:t></w:r>'


def para_xml(runs, align="", before=0, after=0, line=240, border_bottom=False, indent_left=0, hanging=0):
    ppr = [f'<w:spacing w:before="{before}" w:after="{after}" w:line="{line}" w:lineRule="auto"/>']
    if align:
        ppr.append(f'<w:jc w:val="{align}"/>')
    if indent_left or hanging:
        ppr.append(f'<w:ind w:left="{indent_left}" w:hanging="{hanging}"/>')
    if border_bottom:
        ppr.append('<w:pBdr><w:bottom w:val="single" w:sz="6" w:space="1" w:color="000000"/></w:pBdr>')
    inner = "".join(runs) if isinstance(runs, list) else runs
    return f'<w:p><w:pPr>{"".join(ppr)}</w:pPr>{inner}</w:p>'


def two_col_table(rows_data, content_width_twips=10224):
    """Borderless 2-column table for MIT CAPD organization/location and title/dates rows."""
    left_w = int(content_width_twips * 0.68)
    right_w = content_width_twips - left_w
    tbl_pr = (
        '<w:tblPr>'
        f'<w:tblW w:w="{content_width_twips}" w:type="dxa"/>'
        '<w:tblBorders>'
        '<w:top w:val="none"/><w:left w:val="none"/><w:bottom w:val="none"/>'
        '<w:right w:val="none"/><w:insideH w:val="none"/><w:insideV w:val="none"/>'
        '</w:tblBorders>'
        '<w:tblCellMar><w:top w:w="0" w:type="dxa"/><w:left w:w="0" w:type="dxa"/>'
        '<w:bottom w:w="0" w:type="dxa"/><w:right w:w="0" w:type="dxa"/></w:tblCellMar>'
        '</w:tblPr>'
        f'<w:tblGrid><w:gridCol w:w="{left_w}"/><w:gridCol w:w="{right_w}"/></w:tblGrid>'
    )
    tr_parts = []
    for left_text, right_text, bold, italic, size_hp in rows_data:
        c1 = (
            f'<w:tc><w:tcPr><w:tcW w:w="{left_w}" w:type="dxa"/></w:tcPr>'
            f'{para_xml(run_xml(left_text, size_hp=size_hp, bold=bold, italic=italic), after=0, line=240)}</w:tc>'
        )
        c2 = (
            f'<w:tc><w:tcPr><w:tcW w:w="{right_w}" w:type="dxa"/></w:tcPr>'
            f'{para_xml(run_xml(right_text, size_hp=size_hp, bold=False, italic=italic), align="right", after=0, line=240)}</w:tc>'
        )
        tr_parts.append(f"<w:tr>{c1}{c2}</w:tr>")
    return f'<w:tbl>{tbl_pr}{"".join(tr_parts)}</w:tbl>'


def write_docx(out_path, body_parts, top_twips, bottom_twips, left_twips, right_twips):
    sect = (
        "<w:sectPr>"
        '<w:pgSz w:w="12240" w:h="15840"/>'
        f'<w:pgMar w:top="{top_twips}" w:right="{right_twips}" w:bottom="{bottom_twips}" '
        f'w:left="{left_twips}" w:header="360" w:footer="360" w:gutter="0"/>'
        "</w:sectPr>"
    )
    doc_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        f"<w:body>{''.join(body_parts)}{sect}</w:body></w:document>"
    )
    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", CONTENT_TYPES)
        zf.writestr("_rels/.rels", RELS)
        zf.writestr("word/_rels/document.xml.rels", DOC_RELS)
        zf.writestr("word/styles.xml", STYLES_XML)
        zf.writestr("word/document.xml", doc_xml)


def build_resume(data, out_docx):
    """Build MIT CAPD resume .docx from structured JSON.

    Expected JSON keys:
      name: str
      contact: str (e.g. "City, ST • phone • email • linkedin.com/in/handle")
      target_title: str (optional bold target title line, no Summary heading)
      summary: str (optional 3-4 line summary paragraph)
      sections: list of:
        - {type: "experience", heading: "EXPERIENCE", roles: [{org, location, title, dates, bullets: [str]}]}
        - {type: "education", heading: "EDUCATION", entries: [{institution, location, degree, dates, details?: [str]}]}
        - {type: "skills", heading: "SKILLS", groups: [{label, items}]}
        - {type: "bullets", heading: "...", items: [str]}
      font_pt: float (optional, default 10.5; never below 10.0)
      margin_tb_in: float (optional, default 0.6)
      margin_lr_in: float (optional, default 0.7)
    """
    font_pt = max(10.0, float(data.get("font_pt", 10.5)))
    sz = int(round(font_pt * 2))
    m_tb = int(round(float(data.get("margin_tb_in", 0.6)) * 1440))
    m_lr = int(round(float(data.get("margin_lr_in", 0.7)) * 1440))
    content_w = 12240 - (2 * m_lr)

    body = []
    body.append(para_xml(run_xml(str(data["name"]).upper(), size_hp=32, bold=True), align="center", after=20))
    if data.get("contact"):
        body.append(para_xml(run_xml(data["contact"], size_hp=sz), align="center", after=100))
    if data.get("target_title"):
        body.append(para_xml(run_xml(data["target_title"], size_hp=sz, bold=True), after=40))
    if data.get("summary"):
        body.append(para_xml(run_xml(data["summary"], size_hp=sz), after=80))

    for sec in data.get("sections", []):
        heading = str(sec.get("heading", "")).upper()
        if heading:
            body.append(
                para_xml(run_xml(heading, size_hp=sz, bold=True), before=120, after=40, border_bottom=True)
            )
        kind = sec.get("type", "bullets")
        if kind == "experience":
            roles = sec.get("roles", [])
            for idx, role in enumerate(roles):
                if idx > 0:
                    body.append(para_xml(run_xml(" ", size_hp=8), after=0, line=120))
                body.append(
                    two_col_table(
                        [
                            (role.get("org", ""), role.get("location", ""), True, False, sz),
                            (role.get("title", ""), role.get("dates", ""), False, True, sz),
                        ],
                        content_width_twips=content_w,
                    )
                )
                for b in role.get("bullets", []):
                    body.append(
                        para_xml(
                            [run_xml("•  ", size_hp=sz), run_xml(b, size_hp=sz)],
                            after=20,
                            indent_left=320,
                            hanging=180,
                        )
                    )
        elif kind == "education":
            for idx, ed in enumerate(sec.get("entries", [])):
                if idx > 0:
                    body.append(para_xml(run_xml(" ", size_hp=8), after=0, line=120))
                body.append(
                    two_col_table(
                        [
                            (ed.get("institution", ""), ed.get("location", ""), True, False, sz),
                            (ed.get("degree", ""), ed.get("dates", ""), False, True, sz),
                        ],
                        content_width_twips=content_w,
                    )
                )
                for d in ed.get("details", []):
                    body.append(para_xml(run_xml(d, size_hp=sz), after=20))
        elif kind == "skills":
            for grp in sec.get("groups", []):
                label = str(grp.get("label", "")).rstrip(":")
                items = grp.get("items", "")
                if isinstance(items, list):
                    items = ", ".join(items)
                runs = []
                if label:
                    runs.append(run_xml(f"{label}: ", size_hp=sz, bold=True))
                runs.append(run_xml(items, size_hp=sz))
                body.append(para_xml(runs, after=30))
        else:
            for item in sec.get("items", []):
                body.append(
                    para_xml(
                        [run_xml("•  ", size_hp=sz), run_xml(item, size_hp=sz)],
                        after=20,
                        indent_left=320,
                        hanging=180,
                    )
                )

    write_docx(out_docx, body, m_tb, m_tb, m_lr, m_lr)


def build_cover_letter(data, out_docx):
    """Build 1-page cover letter .docx matching `cover-letter-guide.md`.

    Expected JSON keys:
      name: str (header full name)
      contact: str (City, State | Phone | Email | URL)
      date: str (e.g. "December 30, 2026")
      recipient: list[str] (e.g. ["Hiring Manager", "Company Name", "City, ST"])
      salutation: str (e.g. "Dear Hiring Manager:")
      paragraphs: list[str] (four body paragraphs)
      closing: str (optional, default "Sincerely,")
      signature: str (optional, defaults to title-cased name)
    """
    sz = 22  # 11 pt
    margin = 1440  # 1 inch all around
    body = []
    body.append(para_xml(run_xml(str(data["name"]).upper(), size_hp=28, bold=True), after=20, line=250))
    if data.get("contact"):
        body.append(para_xml(run_xml(data["contact"], size_hp=21), after=220))
    body.append(para_xml(run_xml(data["date"], size_hp=sz), after=220))

    recipient = [line for line in data.get("recipient", []) if str(line).strip()]
    for i, line_txt in enumerate(recipient):
        body.append(para_xml(run_xml(line_txt, size_hp=sz), after=220 if i == len(recipient) - 1 else 0))

    body.append(para_xml(run_xml(data.get("salutation", "Dear Hiring Manager:"), size_hp=sz), after=220))
    for p in data.get("paragraphs", []):
        body.append(para_xml(run_xml(p, size_hp=sz), after=220))

    body.append(para_xml(run_xml(data.get("closing", "Sincerely,"), size_hp=sz), after=260))
    sig = data.get("signature") or str(data["name"]).title()
    body.append(para_xml(run_xml(sig, size_hp=sz), after=0))

    write_docx(out_docx, body, margin, margin, margin, margin)


def convert_to_pdf(docx_path, pdf_path):
    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    if not soffice:
        raise RuntimeError("LibreOffice (soffice) not found on PATH; upload the .docx to Google Docs to export PDF.")
    out_dir = Path(pdf_path).resolve().parent
    out_dir.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [soffice, "--headless", "--convert-to", "pdf", "--outdir", str(out_dir), str(docx_path)],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    generated = out_dir / (Path(docx_path).stem + ".pdf")
    if generated.resolve() != Path(pdf_path).resolve():
        shutil.move(str(generated), str(pdf_path))


def self_test():
    with tempfile.TemporaryDirectory(prefix="jsa-doc-test-") as td:
        r_docx = Path(td) / "sample-resume.docx"
        c_docx = Path(td) / "sample-letter.docx"
        build_resume(
            {
                "name": "Alex Candidate",
                "contact": "Seattle, WA • +1 555-0100 • alex@example.com • linkedin.com/in/alex",
                "target_title": "Principal Embedded Systems Engineer | RTOS & Hardware Bring-Up",
                "summary": "Embedded systems leader with 12+ years building production firmware and connected devices.",
                "sections": [
                    {
                        "type": "experience",
                        "heading": "EXPERIENCE",
                        "roles": [
                            {
                                "org": "Acme Robotics",
                                "location": "Seattle, WA",
                                "title": "Principal Firmware Engineer",
                                "dates": "Jan 2021 – Present",
                                "bullets": ["Led FreeRTOS firmware architecture across 10,000+ deployed units."],
                            }
                        ],
                    },
                    {
                        "type": "education",
                        "heading": "EDUCATION",
                        "entries": [
                            {
                                "institution": "State University",
                                "location": "Seattle, WA",
                                "degree": "B.S., Electrical Engineering",
                                "dates": "May 2014",
                            }
                        ],
                    },
                    {
                        "type": "skills",
                        "heading": "SKILLS",
                        "groups": [{"label": "Firmware", "items": ["C", "C++", "FreeRTOS", "Linux"]}],
                    },
                ],
            },
            r_docx,
        )
        build_cover_letter(
            {
                "name": "Alex Candidate",
                "contact": "Seattle, WA | +1 555-0100 | alex@example.com",
                "date": "December 30, 2026",
                "recipient": ["Hiring Manager", "Acme Robotics", "Seattle, WA"],
                "salutation": "Dear Hiring Manager:",
                "paragraphs": ["Paragraph one.", "Paragraph two.", "Paragraph three.", "Paragraph four."],
                "signature": "Alex Candidate",
            },
            c_docx,
        )
        for p in (r_docx, c_docx):
            with zipfile.ZipFile(p) as zf:
                assert "word/document.xml" in zf.namelist()
                xml = zf.read("word/document.xml").decode("utf-8")
                assert FONT in xml
        print(json.dumps({"ok": True, "resume_bytes": r_docx.stat().st_size, "cover_letter_bytes": c_docx.stat().st_size}))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="cmd")

    for kind in ("resume", "cover-letter"):
        p = sub.add_parser(kind)
        p.add_argument("--input", required=True, help="Path to structured JSON input")
        p.add_argument("--docx", required=True, help="Output .docx path")
        p.add_argument("--pdf", help="Optional output .pdf path (via headless LibreOffice)")

    sub.add_parser("self-test")
    args = parser.parse_args()

    if args.cmd == "self-test":
        self_test()
        return
    if args.cmd not in ("resume", "cover-letter"):
        parser.print_help()
        sys.exit(0)

    data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    if args.cmd == "resume":
        build_resume(data, args.docx)
    else:
        build_cover_letter(data, args.docx)

    out = {"ok": True, "kind": args.cmd, "docx": str(Path(args.docx).resolve())}
    if args.pdf:
        convert_to_pdf(args.docx, args.pdf)
        out["pdf"] = str(Path(args.pdf).resolve())
    print(json.dumps(out))


if __name__ == "__main__":
    main()
