"""docstyle.py : one look for every Word file: Arial, blue headings, bordered tables, Letter paper."""
def style(p):
  import docx
  from docx.shared import Pt,Inches,RGBColor
  from docx.oxml.ns import qn
  from docx.oxml import OxmlElement
  d=docx.Document(p)
  for s in d.sections: s.left_margin=s.right_margin=Inches(.8); s.top_margin=s.bottom_margin=Inches(.7); s.page_width=Inches(8.5); s.page_height=Inches(11)
  sz={'Heading 1':18,'Heading 2':15,'Heading 3':12,'Heading 4':11}
  for st in d.styles:
    if st.type!=1: continue
    f=st.element.get_or_add_rPr().find(qn('w:rFonts'))
    if f is None: f=OxmlElement('w:rFonts'); st.element.get_or_add_rPr().append(f)
    for k in list(f.attrib): del f.attrib[k]
    for k in ('ascii','hAnsi','cs','eastAsia'): f.set(qn('w:'+k),'Arial')
    st.font.size=Pt(sz.get(st.name,10)); 
    if st.name in sz: st.font.color.rgb=RGBColor(0x1f,0x3a,0x5f); st.font.bold=True; st.font.italic=False; st.paragraph_format.keep_with_next=True; st.paragraph_format.space_before=Pt(12 if st.name!='Heading 2' else 18); st.paragraph_format.space_after=Pt(4)
    else: st.paragraph_format.space_after=Pt(5); st.paragraph_format.space_before=Pt(0)
  for t in d.tables:
    pr=t._tbl.tblPr; b=OxmlElement('w:tblBorders')
    for e in ('top','left','bottom','right','insideH','insideV'):
      x=OxmlElement('w:'+e); x.set(qn('w:val'),'single'); x.set(qn('w:sz'),'4'); x.set(qn('w:color'),'BFBFBF'); b.append(x)
    pr.append(b)
    for i,rw in enumerate(t.rows):
      trp=rw._tr.get_or_add_trPr(); cs=OxmlElement('w:cantSplit'); trp.append(cs)
      for c in rw.cells:
        if i==0:
          sh=OxmlElement('w:shd'); sh.set(qn('w:val'),'clear'); sh.set(qn('w:fill'),'E8EEF5'); c._tc.get_or_add_tcPr().append(sh)
        for q in c.paragraphs:
          q.paragraph_format.space_after=Pt(2)
          for n in q.runs:
            n.font.size=Pt(9)
            if i==0: n.font.bold=True
  d.save(p)
