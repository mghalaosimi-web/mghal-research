from pathlib import Path
import re, subprocess, hashlib
from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from pypdf import PdfReader

ROOT=Path(".")
SRC=ROOT/"research/arabic-mobile-wallet-receipts/manuscript/main.md"
OUT=ROOT/"production"
BRANDING=ROOT/"research/arabic-mobile-wallet-receipts/assets/branding"
LOGO=BRANDING/"Screenshot_٢٠٢٦١٢١٨_٠٢١٣٢٠_Google.jpg"
for p in (SRC, LOGO):
    if not p.is_file(): raise RuntimeError(f"Missing required source asset: {p}")
if not LOGO.read_bytes().startswith(b"\xff\xd8"): raise RuntimeError("Official logo must remain the supplied JPEG.")
OUT.mkdir(exist_ok=True)
raw=SRC.read_text(encoding="utf-8")
title=next((line[2:].strip() for line in raw.splitlines() if line.startswith("# ")), "Detecting Manipulated Arabic Mobile-Wallet Receipt Screenshots: A Preliminary Evidence Map")
authors=[
("Mohammed Ghaleb Alaosimi*¹","m.gh.alaosimi@gmail.com","https://orcid.org/0009-0000-6007-3170"),
("Arfat Abdullah Alkamly¹","alkamlyrfat@gmail.com","https://orcid.org/0009-0008-1348-5146"),
("Omar Adel Al Hosn¹","oameradla@gmail.com","https://orcid.org/0009-0009-4641-0455")]
aff="¹Department of Information Technology, Al-Manar University College, Yemen (ROR: https://ror.org/00fnphk74)"
ack="The authors sincerely thank Prof. Dr. Abdul Razzaq Al Ahdal for his academic supervision and guidance throughout this research project."
contrib=("Mohammed Ghaleb Alaosimi: Conceptualization, Methodology, Project administration, Software, Formal analysis, Data curation, Writing – original draft, Writing – review & editing. "
"Arfat Abdullah Alkamly: Investigation, Data curation, Validation, Resources, Writing – review & editing. "
"Omar Adel Al Hosn: Investigation, Validation, Visualization, Formal analysis, Writing – review & editing.")
# Remove Arabic-only material and author-supplied draft placeholders from the English manuscript.
raw=re.sub(r"(?m)^\*\*Arabic title:\*\*.*\n?","",raw)
raw=re.sub(r"(?ms)^## الملخص العربي\s.*?(?=^## 1\. Introduction\s*)","",raw)
raw=re.sub(r"(?m)^### Funding\s*\n.*?(?=^### Conflicts of interest)", "### Funding\nAuthor confirmation required before submission; no funding statement is asserted in this internal draft.\n\n", raw, count=1, flags=re.S)
raw=re.sub(r"(?m)^### Conflicts of interest\s*\n.*?(?=^### Author contributions)", "### Conflicts of interest\nAuthor confirmation required before submission; no conflict-of-interest declaration is asserted in this internal draft.\n\n", raw, count=1, flags=re.S)
raw=re.sub(r"(?m)^### Author contributions\s*\n.*?(?=^### Acknowledgements)", "### Author contributions\n"+contrib+"\n\n", raw, count=1, flags=re.S)
raw=re.sub(r"(?m)^### Acknowledgements\s*\n.*?(?=^### Use of AI-assisted tools)", "### Acknowledgements\n"+ack+"\n\n", raw, count=1, flags=re.S)
raw=re.sub(r"(?m)^### Ethics approval\s*\n.*?(?=^### Consent to participate)", "### Ethics approval\nAuthor and institutional confirmation required before submission; this internal draft does not assert an ethics determination.\n\n", raw, count=1, flags=re.S)
# Remove any remaining Arabic-script lines or paragraphs; report the result in QA.
raw="\n".join(line for line in raw.splitlines() if not re.search(r"[\u0600-\u06FF]", line))
BLUE="00629B"; PALE="EAF2F7"; DARK="243746"
doc=Document()
sec=doc.sections[0]
sec.page_width=Inches(8.5); sec.page_height=Inches(11)
sec.top_margin=Inches(.75); sec.bottom_margin=Inches(.8); sec.left_margin=Inches(.72); sec.right_margin=Inches(.72)
sec.different_first_page_header_footer=True
normal=doc.styles["Normal"]; normal.font.name="Times New Roman"; normal.font.size=Pt(10)
normal._element.rPr.rFonts.set(qn("w:eastAsia"),"Times New Roman")
normal.paragraph_format.space_after=Pt(4); normal.paragraph_format.line_spacing=1.08
for nm,size in [("Heading 1",13),("Heading 2",11),("Heading 3",10)]:
    st=doc.styles[nm]; st.font.name="Times New Roman"; st.font.size=Pt(size); st.font.bold=True
    st.font.color.rgb=RGBColor.from_string(BLUE); st.paragraph_format.keep_with_next=True
    st.paragraph_format.space_before=Pt(10); st.paragraph_format.space_after=Pt(4)
def run(p,text,bold=False,italic=False,size=10,color=None,font="Times New Roman"):
    r=p.add_run(text); r.bold=bold; r.italic=italic; r.font.name=font; r.font.size=Pt(size)
    r._element.get_or_add_rPr().rFonts.set(qn("w:eastAsia"),font)
    if color: r.font.color.rgb=RGBColor.from_string(color)
    return r
def shade(cell,fill):
    tcPr=cell._tc.get_or_add_tcPr(); shd=OxmlElement("w:shd"); shd.set(qn("w:fill"),fill); tcPr.append(shd)
def set_cell_border(cell, **kwargs):
    tc=cell._tc; tcPr=tc.get_or_add_tcPr(); borders=tcPr.first_child_found_in("w:tcBorders")
    if borders is None: borders=OxmlElement("w:tcBorders"); tcPr.append(borders)
    for edge in ("top","left","bottom","right","insideH","insideV"):
        if edge in kwargs:
            tag="w:"+edge; element=borders.find(qn(tag))
            if element is None: element=OxmlElement(tag); borders.append(element)
            for key,val in kwargs[edge].items(): element.set(qn("w:"+key),str(val))
def page_field(p):
    r=p.add_run(); fld=OxmlElement("w:fldSimple"); fld.set(qn("w:instr"),"PAGE"); r._r.addnext(fld)
# First-page title cover: white opaque panel for the authentic, unchanged institutional logo.
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=Pt(38); p.paragraph_format.space_after=Pt(18)
t=doc.add_table(rows=1,cols=1); t.alignment=WD_TABLE_ALIGNMENT.CENTER; t.autofit=False; t.columns[0].width=Inches(1.55)
c=t.cell(0,0); c.width=Inches(1.55); c.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER; shade(c,"FFFFFF")
for edge in ("top","left","bottom","right"): set_cell_border(c,**{edge:{"val":"nil"}})
pp=c.paragraphs[0]; pp.alignment=WD_ALIGN_PARAGRAPH.CENTER; pp.add_run().add_picture(str(LOGO),width=Inches(1.35))
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=Pt(26); p.paragraph_format.space_after=Pt(7)
run(p,"AL-MANAR UNIVERSITY COLLEGE",True,False,13,BLUE,"Arial")
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_after=Pt(24)
run(p,"DEPARTMENT OF INFORMATION TECHNOLOGY",True,False,9,DARK,"Arial")
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=Pt(10); p.paragraph_format.space_after=Pt(20)
run(p,title,True,False,21,BLUE,"Arial")
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_after=Pt(5)
run(p,"PRELIMINARY SCOPING EVIDENCE MAP — REVIEW IN PROGRESS",True,False,9,DARK,"Arial")
for idx,(name,email,orcid) in enumerate(authors):
    p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_after=Pt(2)
    run(p,name,True,False,10)
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=Pt(8)
run(p,aff,False,False,8)
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
run(p,"Corresponding author: Mohammed Ghaleb Alaosimi | m.gh.alaosimi@gmail.com",False,False,8)
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=Pt(28)
run(p,"December 2026",True,False,10,DARK)
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
run(p,"INTERNAL ACADEMIC DRAFT",True,False,8,"777777")
# Contents page with native Word fields (updated by Word/LibreOffice when fields refresh).
doc.add_page_break()
p=doc.add_paragraph(); run(p,"CONTENTS",True,False,16,BLUE,"Arial")
p=doc.add_paragraph(); p.paragraph_format.space_before=Pt(8); run(p,"TOC_ENTRIES_PLACEHOLDER",False,False,9)
p=doc.add_paragraph(); p.paragraph_format.space_before=Pt(12); run(p,"LIST OF TABLES AND FIGURES",True,False,11,BLUE,"Arial")
p=doc.add_paragraph(); run(p,"TABLES_PLACEHOLDER",False,False,9)
p=doc.add_paragraph(); run(p,"Figures: None.",False,False,9)
# Front matter / abstract page.
doc.add_page_break()
p=doc.add_paragraph(); run(p,"ABSTRACT",True,False,13,BLUE,"Arial")
m=re.search(r"## Abstract\s*(.*?)\n## 1\. Introduction",raw,re.S)
abstract=m.group(1).strip() if m else ""
abstract=re.sub(r"(?m)^###\s*","",abstract)
abstract=re.sub(r"\*\*Keywords:\*\*.*","",abstract).strip()
abstract=re.sub(r"\s+"," ",abstract)
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY; p.paragraph_format.first_line_indent=Inches(.2)
run(p,abstract,False,False,9)
kw=re.search(r"\*\*Keywords:\*\*\s*(.*)",raw)
p=doc.add_paragraph(); p.paragraph_format.space_before=Pt(6)
run(p,"INDEX TERMS — ",True,False,9,BLUE)
run(p,kw.group(1).strip() if kw else "Arabic OCR; digital image forensics; mobile-wallet receipts; image manipulation; messaging-app recompression; scoping review.",False,False,9)
p=doc.add_paragraph(); p.paragraph_format.space_before=Pt(8)
run(p,"AUTHOR INFORMATION",True,False,10,BLUE)
for name,email,orcid in authors:
    p=doc.add_paragraph(); p.paragraph_format.space_after=Pt(1); run(p,name+" | "+email+" | "+orcid,False,False,8)
p=doc.add_paragraph(); run(p,"ACKNOWLEDGEMENTS",True,False,9,BLUE)
p=doc.add_paragraph(); run(p,ack,False,False,8)
# New section for article body, two columns, with running header/footer and page numbering.
bodysec=doc.add_section(WD_SECTION.NEW_PAGE)
bodysec.page_width=Inches(8.5); bodysec.page_height=Inches(11)
bodysec.top_margin=Inches(.72); bodysec.bottom_margin=Inches(.78); bodysec.left_margin=Inches(.65); bodysec.right_margin=Inches(.65)
bodysec.header_distance=Inches(.3); bodysec.footer_distance=Inches(.35)
cols=bodysec._sectPr.xpath("./w:cols")
if cols: cols[0].set(qn("w:num"),"2"); cols[0].set(qn("w:space"),"360")
h=bodysec.header; h.is_linked_to_previous=False
hp=h.paragraphs[0]; hp.alignment=WD_ALIGN_PARAGRAPH.LEFT
run(hp,"M. G. Alaosimi et al. | Arabic Mobile-Wallet Receipt Screenshot Forensics",False,True,8,"666666")
hp.add_run().add_picture(str(LOGO),height=Cm(.72))
f=bodysec.footer; f.is_linked_to_previous=False
fp=f.paragraphs[0]; fp.alignment=WD_ALIGN_PARAGRAPH.CENTER
run(fp,"AL-MANAR UNIVERSITY COLLEGE  •  INTERNAL DRAFT  •  ",True,False,7,"666666"); page_field(fp)
# Keep first page of body single-column title is already on cover; use two-column body.
# Parse markdown body; preserve paragraphs and references while applying proper hierarchy.
start=raw.find("## 1. Introduction")
if start<0: raise RuntimeError("Introduction heading missing after English-only normalization.")
body=raw[start:]
lines=body.splitlines(); i=0; table_count=0
while i<len(lines):
    line=lines[i].rstrip()
    if not line.strip(): i+=1; continue
    if line.startswith("|") and i+1<len(lines) and re.match(r"\|[\s:|-]+\|",lines[i+1]):
        rows=[]
        while i<len(lines) and lines[i].startswith("|"):
            cells=[x.strip() for x in lines[i].strip().strip("|").split("|")]
            if not all(re.fullmatch(r":?-{2,}:?",x or "-") for x in cells): rows.append(cells)
            i+=1
        if rows:
            table_count+=1
            cap=doc.add_paragraph(); cap.paragraph_format.keep_with_next=True; cap.paragraph_format.space_before=Pt(5); cap.paragraph_format.space_after=Pt(3)
            run(cap,"Table 1. Cross-domain evidence summary",True,False,8,BLUE)
            n=max(map(len,rows)); t=doc.add_table(rows=0,cols=n); t.alignment=WD_TABLE_ALIGNMENT.CENTER
            t.autofit=True
            for ri,data in enumerate(rows):
                row=t.add_row()
                trPr=row._tr.get_or_add_trPr(); cant=OxmlElement("w:cantSplit"); trPr.append(cant)
                if ri==0:
                    hdr=OxmlElement("w:tblHeader"); hdr.set(qn("w:val"),"true"); trPr.append(hdr)
                for ci in range(n):
                    cell=row.cells[ci]; cell.text=data[ci] if ci<len(data) else ""; cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
                    if ri==0: shade(cell,PALE)
                    for edge in ("top","left","right","bottom"):
                        set_cell_border(cell,**{edge:{"val":"nil"}})
                    set_cell_border(cell,bottom={"val":"single","sz":"4","color":"AAB7C4"})
                    for pp in cell.paragraphs:
                        pp.paragraph_format.space_after=Pt(1)
                        for rr in pp.runs:
                            rr.font.name="Times New Roman"; rr.font.size=Pt(7.5); rr.bold=(ri==0)
            p=doc.add_paragraph(); p.paragraph_format.space_after=Pt(4)
        continue
    if line.startswith("# "):
        p=doc.add_paragraph(style="Heading 1"); run(p,line[2:].strip(),True,False,13,BLUE)
    elif line.startswith("## "):
        p=doc.add_paragraph(style="Heading 1"); run(p,line[3:].strip().upper(),True,False,11,BLUE)
    elif line.startswith("### "):
        p=doc.add_paragraph(style="Heading 2"); run(p,line[4:].strip(),True,True,10,DARK)
    elif line.startswith("#### "):
        p=doc.add_paragraph(style="Heading 3"); run(p,line[5:].strip(),False,True,9,DARK)
    elif line.startswith("**") and line.endswith("**"):
        p=doc.add_paragraph(); p.paragraph_format.keep_with_next=True; run(p,line.strip("*"),True,False,9,BLUE)
    elif line.startswith("- ") or line.startswith("* "):
        p=doc.add_paragraph(style="List Bullet"); p.paragraph_format.space_after=Pt(2); run(p,line[2:],False,False,9)
    elif re.match(r"^\[\d+\]\s",line):
        p=doc.add_paragraph(); p.paragraph_format.left_indent=Inches(.13); p.paragraph_format.first_line_indent=Inches(-.13); p.paragraph_format.space_after=Pt(2); p.alignment=WD_ALIGN_PARAGRAPH.LEFT
        run(p,line,False,False,8)
    else:
        p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.first_line_indent=Inches(.16); p.paragraph_format.widow_control=True
        p.paragraph_format.keep_together=False
        chunks=re.split(r"(\*\*.*?\*\*|\*.*?\*)",line)
        for x in chunks:
            if x.startswith("**") and x.endswith("**"): run(p,x[2:-2],True,False,9)
            elif x.startswith("*") and x.endswith("*"): run(p,x[1:-1],False,True,9)
            else: run(p,x,False,False,9.5)
    i+=1
# Request field refresh on open; TOC/list fields are native and remain editable.
settings=doc.settings.element
upd=OxmlElement("w:updateFields"); upd.set(qn("w:val"),"true"); settings.append(upd)
doc.core_properties.title=title
doc.core_properties.author="Mohammed Ghaleb Alaosimi; Arfat Abdullah Alkamly; Omar Adel Al Hosn"
doc.core_properties.subject="English-only preliminary scoping evidence map; review in progress"
doc.save(OUT/"Arabic_Mobile_Wallet_Receipt_Scoping_Review_Internal.docx")
pdf_output=OUT/"Arabic_Mobile_Wallet_Receipt_Scoping_Review_Internal.pdf"
pdf_output.unlink(missing_ok=True)
subprocess.run(["libreoffice","--headless","--convert-to","pdf","--outdir",str(OUT),str(OUT/"Arabic_Mobile_Wallet_Receipt_Scoping_Review_Internal.docx")],check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
# Populate a real static contents page from the first rendered PDF pass.
pdf_first=PdfReader(str(OUT/"Arabic_Mobile_Wallet_Receipt_Scoping_Review_Internal.pdf"))
page_texts=[(p.extract_text() or "") for p in pdf_first.pages]
def norm(value):
    return re.sub(r"[^a-z0-9]+","",value.lower())
toc=[]
for heading in [x[3:].strip() for x in raw.splitlines() if x.startswith("## ") and x[3:].strip().lower() not in ("abstract",)]:
    key=norm(heading)
    page_no=next((i+1 for i,txt in enumerate(page_texts) if key and key in norm(txt)),None)
    if heading.strip().lower()=="references":
        page_no=next((i+1 for i,txt in enumerate(page_texts) if re.search(r"(?im)^REFERENCES\s*$",txt)),None)
    toc.append(f"{heading}  ................................  {page_no if page_no else '—'}")
table_page=next((i+1 for i,txt in enumerate(page_texts) if "Table 1. Cross-domain evidence summary" in txt),None)
doc2=Document(OUT/"Arabic_Mobile_Wallet_Receipt_Scoping_Review_Internal.docx")
for para in doc2.paragraphs:
    if para.text=="TOC_ENTRIES_PLACEHOLDER":
        para.text="\n".join(toc)
        for rr in para.runs: rr.font.name="Times New Roman"; rr.font.size=Pt(8.5)
    elif para.text=="TABLES_PLACEHOLDER":
        para.text=f"Table 1. Cross-domain evidence summary  ................................  {table_page if table_page else '—'}"
        for rr in para.runs: rr.font.name="Times New Roman"; rr.font.size=Pt(8.5)
doc2.save(OUT/"Arabic_Mobile_Wallet_Receipt_Scoping_Review_Internal.docx")
pdf_output.unlink(missing_ok=True)
subprocess.run(["libreoffice","--headless","--convert-to","pdf","--outdir",str(OUT),str(OUT/"Arabic_Mobile_Wallet_Receipt_Scoping_Review_Internal.docx")],check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
pdf=PdfReader(str(OUT/"Arabic_Mobile_Wallet_Receipt_Scoping_Review_Internal.pdf"))
alltext="\n".join((p.extract_text() or "") for p in pdf.pages)
if re.search(r"[\u0600-\u06FF]", alltext):
    raise RuntimeError("Arabic-script content remains in the generated PDF; refusing to publish.")
refs=sorted(set(re.findall(r"(?m)^\[(\d+)\]",raw)),key=int)
cites=sorted(set(int(n) for group in re.findall(r"\[([0-9,;\s–-]+)\]",raw) for n in re.findall(r"\d+",group)))
qa=[
"Production QA — Al-Manar English-only manuscript",
f"Manuscript title: {title}",
f"PDF pages: {len(pdf.pages)}",
f"English manuscript word count: {len(re.findall(r'\b[\w-]+\b',raw))}",
f"Unique bibliography entries: {len(refs)}",
f"Unique in-text citation numbers: {len(cites)}",
f"Reference numbers missing from citations: {sorted(set(map(int,refs))-set(cites))}",
f"Citation numbers missing from bibliography: {sorted(set(cites)-set(map(int,refs)))}",
f"Arabic-script characters in manuscript source after normalization: {len(re.findall(r'[\u0600-\u06FF]',raw))}",
f"Arabic-script characters extracted from PDF: {len(re.findall(r'[\u0600-\u06FF]',alltext))}",
f"Tables rendered from Markdown: {table_count}",
f"Official logo SHA-256: {hashlib.sha256(LOGO.read_bytes()).hexdigest()}",
f"DOCX bytes: {(OUT/'Arabic_Mobile_Wallet_Receipt_Scoping_Review_Internal.docx').stat().st_size}",
f"PDF bytes: {(OUT/'Arabic_Mobile_Wallet_Receipt_Scoping_Review_Internal.pdf').stat().st_size}",
"Front matter: dedicated cover, populated static contents with page references, list of tables, figures status, abstract, index terms, author details.",
"Contents: "+str(len(toc))+" section entries with page references.",
f"Table index: Table 1. Cross-domain evidence summary — page {table_page}.",
"Figures: none present in source manuscript.",
"Logo treatment: original supplied JPEG placed on opaque white cell; no transparency conversion or logo redesign.",
"Scope caveat: search/screening remain incomplete; no final included-study count is claimed.",
"Visual page-by-page inspection: pending; automated production is not visual acceptance."
]
(OUT/"QA_summary.txt").write_text("\n".join(qa)+"\n",encoding="utf-8")
print("\n".join(qa))
