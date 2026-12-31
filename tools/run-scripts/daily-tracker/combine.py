"""combine.py out.xlsx day...: all task tabs of out/<day>.xlsx in one workbook, so one upload is enough. Tabs: '<day> Today', '<day> More', 'How am I doing'."""
import sys,openpyxl
from copy import copy
o=openpyxl.Workbook(); o.remove(o.active)
for day in sys.argv[2:]:
    w=openpyxl.load_workbook(f'out/{day}.xlsx')
    for s in w:
        if s.title=='Activity log': continue
        t=o.create_sheet({'Today':day+' Today','More if you want':day+' More'}.get(s.title,s.title))
        for row in s.iter_rows():
            for c in row:
                if not c.has_style and c.value is None: continue
                e=t.cell(c.row,c.column,c.value); e.font=copy(c.font); e.fill=copy(c.fill); e.alignment=copy(c.alignment)
        for k,v in s.column_dimensions.items(): t.column_dimensions[k].width=v.width; t.column_dimensions[k].hidden=v.hidden
        for k,v in s.row_dimensions.items():
            if v.height: t.row_dimensions[k].height=v.height
        for m in s.merged_cells.ranges: t.merge_cells(str(m))
        t.freeze_panes=s.freeze_panes
o.save(sys.argv[1])
