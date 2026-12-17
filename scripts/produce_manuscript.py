from pathlib import Path
import re, urllib.request, subprocess, shutil, os
from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT=Path(".")
SRC=ROOT/"research/arabic-mobile-wallet-receipts/manuscript/main.md"
OUT=ROOT/"production"
OUT.mkdir(exist_ok=True)
LOGO=OUT/"almanar-official-logo.png"
LOGO_URL="https://mus.edu.ye/wp-content/uploads/2026/10/55-scaled.png"
req=urllib.request.Request(LOGO_URL, headers={"User-Agent":"Mozilla/5.0 (compatible; MGHAL-ManuscriptBot/1.0)"})
with urllib.request.urlopen(req, timeout=45) as response:
    logo_bytes=response.read()
if len(logo_bytes) < 1000 or not (logo_bytes.startswith(b"\x89PNG\r\n\x1a\n") or logo_bytes.startswith(b"\xff\xd8")):
    raise RuntimeError(f"Official college logo download returned invalid image data ({len(logo_bytes)} bytes)")
LOGO.write_bytes(logo_bytes)
raw=SRC.read_text(encoding="utf-8")
title="Detecting Manipulated Arabic Mobile-Wallet Receipt Screenshots: A Scoping Review of Image Forensics, Arabic OCR, and Messaging-App Recompression"
authors=[
("Mohammed Ghaleb Alaosimi*¹","m.gh.alaosimi@gmail.com","https://orcid.org/0009-0000-6007-3170"),
("Arfat Abdullah Alkamly¹","alkamlyrfat@gmail.com","https://orcid.org/0009-0008-1348-5146"),
("Omar Adel Al Hosn¹","oameradla@gmail.com","https://orcid.org/0009-0009-4641-0455")]
aff="¹Department of Information Technology, Al-Manar University College, Yemen (ROR: https://ror.org/00fnphk74)"
ack="The authors sincerely thank Prof. Dr. Abdul Razzaq Al Ahdal (Alahdal201211@gmail.com) for his academic supervision and guidance throughout this research project."
contrib=("Mohammed Ghaleb Alaosimi: Conceptualization, Methodology, Project administration, Software, Formal analysis, Data curation, Writing – original draft, Writing – review & editing. "
"Arfat Abdullah Alkamly: Investigation, Data curation, Validation, Resources, Writing – review & editing. "
"Omar Adel Al Hosn: Investigation, Validation, Visualization, Formal analysis, Writing – review & editing.")
# Replace the draft declarations with author-approved statements.
raw=re.sub(r"(### Funding\s*\n).*?(?=\n### Conflicts of interest)",r"\1No funding was received for this research.\n",raw,flags=re.S)
raw=re.sub(r"(### Conflicts of interest\s*\n).*?(?=\n### Author contributions)",r"\1The authors declare no conflict of interest.\n",raw,flags=re.S)
raw=re.sub(r"(### Author contributions\s*\n).*?(?=\n### Acknowledgements)",r"\1"+contrib+"\n",raw,flags=re.S)
raw=re.sub(r"(### Acknowledgements\s*\n).*?(?=\n### Use of AI-assisted tools)",r"\1"+ack+"\n",raw,flags=re.S)
raw=re.sub(r"(### Ethics approval\s*\n).*?(?=\n### Consent to participate)",r"\1Not applicable; this study is a review of published literature and does not involve new human-participant data.\n",raw,flags=re.S)
# Build from Markdown source, preserving all source text except the approved declaration replacements.
doc=Document()
sec=doc.sections[0]
sec.page_width=Inches(8.5); sec.page_height=Inches(11)
sec.top_margin=Inches(.75); sec.bottom_margin=Inches(1.0); sec.left_margin=Inches(.625); sec.right_margin=Inches(.625)
sec.header_distance=Inches(.28); sec.footer_distance=Inches(.42)
style=doc.styles["Normal"]; style.font.name="Times New Roman"; style.font.size=Pt(10)
style._element.rPr.rFonts.set(qn("w:eastAsia"),"Times New Roman")
style.paragraph_format.space_after=Pt(0); style.paragraph_format.line_spacing=1.0
BLUE="00629B"
def set_cell_shading(cell, fill):
    tcPr=cell._tc.get_or_add_tcPr(); shd=OxmlElement("w:shd"); shd.set(qn("w:fill"),fill); tcPr.append(shd)
def set_repeat_table_header(row):
    trPr=row._tr.get_or_add_trPr(); el=OxmlElement("w:tblHeader"); el.set(qn("w:val"),"true"); trPr.append(el)
def add_run(p, text, bold=False, italic=False, size=10, color=None):
    r=p.add_run(text); r.bold=bold; r.italic=italic; r.font.name="Times New Roman"; r.font.size=Pt(size)
    r._element.get_or_add_rPr().rFonts.set(qn("w:eastAsia"),"Times New Roman")
    if color: r.font.color.rgb=RGBColor.from_string(color)
    return r
# Header: exact original logo image, no redraw or recoloring.
h=sec.header
hp=h.paragraphs[0]; hp.alignment=WD_ALIGN_PARAGRAPH.LEFT
add_run(hp,"Manuscript Draft — December 2026 | Scoping Review (PRISMA-ScR)",False,False,8,"666666")
lp=h.add_paragraph(); lp.alignment=WD_ALIGN_PARAGRAPH.RIGHT
lp.add_run().add_picture(str(LOGO),height=Cm(1.65))
# Footer
fp=sec.footer.paragraphs[0]; add_run(fp,"AL-MANAR UNIVERSITY COLLEGE — DRAFT COPY",True,False,8,"555555")
fp.paragraph_format.tab_stops.add_tab_stop(Inches(6.9))
add_run(fp,"\t")
fld=OxmlElement("w:fldSimple"); fld.set(qn("w:instr"),"PAGE"); fp._p.append(fld)
# Page 1 title and author metadata
p=doc.add_paragraph(); p.paragraph_format.space_before=Pt(5); p.paragraph_format.space_after=Pt(9)
add_run(p,title,True,False,23,BLUE)
p=doc.add_paragraph(); p.paragraph_format.space_after=Pt(4)
for i,(name,email,orcid) in enumerate(authors):
    if i: p.add_run("\n")
    add_run(p,name,True,False,11)
p=doc.add_paragraph(); p.paragraph_format.space_after=Pt(3); add_run(p,aff,False,False,9)
p=doc.add_paragraph(); p.paragraph_format.space_after=Pt(2); add_run(p,"*Corresponding author: Mohammed Ghaleb Alaosimi — m.gh.alaosimi@gmail.com",False,False,9)
for name,email,orcid in authors:
    p=doc.add_paragraph(); p.paragraph_format.space_after=Pt(0); add_run(p,f"{name.split('*')[0]} | {email} | ORCID: {orcid}",False,False,8)
p=doc.add_paragraph(); add_run(p,"ACKNOWLEDGMENTS",True,False,9,BLUE)
p=doc.add_paragraph(); add_run(p,ack,False,False,8)
# extract abstract and keywords from markdown; present as one full-width block.
m=re.search(r"## Abstract\s*(.*?)\n## الملخص العربي",raw,re.S)
abstract=m.group(1).strip() if m else ""
parts=re.findall(r"### (Background|Objective|Methods|Results|Conclusions)\s*\n(.*?)(?=\n### |\Z)",abstract,re.S)
abstract_text=" ".join(re.sub(r"\s+"," ",x[1]).strip() for x in parts)
p=doc.add_paragraph(); p.paragraph_format.space_before=Pt(7); add_run(p,"ABSTRACT",True,False,10,BLUE)
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY; add_run(p,abstract_text,False,False,9)
kw=re.search(r"\*\*Keywords:\*\*\s*(.*)",abstract)
p=doc.add_paragraph(); p.paragraph_format.space_after=Pt(7); add_run(p,"INDEX TERMS  ",True,False,9,BLUE); add_run(p,(kw.group(1).strip() if kw else "Arabic OCR, digital image forensics, forgery detection, messaging-app recompression, mobile-wallet receipts, PRISMA-ScR, scoping review."),False,False,9)
# Preserve the complete Arabic abstract as a first-page, full-width block.
ar_match=re.search(r"## الملخص العربي\s*(.*?)\n## 1\. Introduction",raw,re.S)
if not ar_match: raise RuntimeError("Arabic abstract section was not found in manuscript source")
ar_lines=ar_match.group(1).strip().splitlines()
p=doc.add_paragraph(); p.paragraph_format.space_before=Pt(5); add_run(p,"الملخص العربي",True,False,10,BLUE)
for al in ar_lines:
    al=al.strip()
    if not al: continue
    p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.RIGHT
    pPr=p._p.get_or_add_pPr(); bidi=OxmlElement("w:bidi"); pPr.append(bidi)
    if al.startswith("### "):
        add_run(p,al[4:],True,False,9,BLUE)
    elif al.startswith("**الكلمات المفتاحية:**"):
        add_run(p,al.replace("**",""),True,False,8)
    else:
        add_run(p,al,False,False,8)
# New two-column section after the first-page front matter.
s2=doc.add_section(WD_SECTION.CONTINUOUS)
s2.page_width=Inches(8.5); s2.page_height=Inches(11)
s2.top_margin=Inches(.75); s2.bottom_margin=Inches(1.0); s2.left_margin=Inches(.625); s2.right_margin=Inches(.625)
s2.header_distance=Inches(.28); s2.footer_distance=Inches(.42)
cols=s2._sectPr.xpath("./w:cols")
if cols:
    cols[0].set(qn("w:num"),"2"); cols[0].set(qn("w:space"),"360")
# Running header + footer inherited; adjust header text and add small original logo.
h2=s2.header; h2.is_linked_to_previous=False; ph=h2.paragraphs[0]; ph.clear()
add_run(ph,"M. G. Alaosimi et al.: Detecting Manipulated Arabic Mobile-Wallet Receipt Screenshots",False,True,8,"666666")
ph.add_run().add_picture(str(LOGO),height=Cm(0.85))
# Markdown body after Arabic abstract; preserve all remaining content including tables and references.
body=raw.split("## الملخص العربي",1)[1]
# Remove Arabic abstract block, retain sections beginning at Introduction.
body=body.split("## 1. Introduction",1)[1]
lines=("## 1. Introduction"+body).splitlines()
i=0
while i<len(lines):
    line=lines[i].rstrip()
    if not line.strip(): i+=1; continue
    if line.startswith("|") and i+1<len(lines) and re.match(r"\|[\s:|-]+\|",lines[i+1]):
        rows=[]
        while i<len(lines) and lines[i].startswith("|"):
            cells=[c.strip() for c in lines[i].strip().strip("|").split("|")]
            if not all(re.fullmatch(r":?-{2,}:?",c or "-") for c in cells): rows.append(cells)
            i+=1
        if rows:
            n=max(map(len,rows)); t=doc.add_table(rows=0, cols=n); t.alignment=WD_TABLE_ALIGNMENT.CENTER
            for ri,rowdata in enumerate(rows):
                row=t.add_row()
                for ci in range(n):
                    cell=row.cells[ci]; cell.text=rowdata[ci] if ci<len(rowdata) else ""
                    cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
                    for pp in cell.paragraphs:
                        pp.paragraph_format.space_after=Pt(0)
                        for rr in pp.runs: rr.font.name="Times New Roman"; rr.font.size=Pt(8); rr.bold=(ri==0)
                    if ri==0: set_cell_shading(cell,"E8F1F6")
                if ri==0: set_repeat_table_header(row)
            doc.add_paragraph()
        continue
    if line.startswith("# "):
        p=doc.add_paragraph(); add_run(p,line[2:].strip(),True,False,12,BLUE)
    elif line.startswith("## "):
        p=doc.add_paragraph(); p.paragraph_format.keep_with_next=True; add_run(p,line[3:].strip().upper(),True,False,10,BLUE)
    elif line.startswith("### "):
        p=doc.add_paragraph(); p.paragraph_format.keep_with_next=True; add_run(p,line[4:].strip(),True,True,10)
    elif line.startswith("#### "):
        p=doc.add_paragraph(); add_run(p,line[5:].strip(),False,True,9)
    elif line.startswith("**") and line.endswith("**"):
        p=doc.add_paragraph(); add_run(p,line.strip("*"),True,False,9)
    elif line.startswith("- ") or line.startswith("* "):
        p=doc.add_paragraph(style="List Bullet"); add_run(p,line[2:],False,False,9)
    elif re.match(r"^\[\d+\]\s",line):
        p=doc.add_paragraph(); p.paragraph_format.left_indent=Inches(.12); p.paragraph_format.first_line_indent=Inches(-.12); p.paragraph_format.space_after=Pt(1)
        add_run(p,line,False,False,8)
    else:
        # Inline markdown emphasis; keep text content intact.
        p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.widow_control=True
        chunks=re.split(r"(\*\*.*?\*\*|\*.*?\*)",line)
        for c in chunks:
            if c.startswith("**") and c.endswith("**"): add_run(p,c[2:-2],True,False,9 if line.startswith("**") else 10)
            elif c.startswith("*") and c.endswith("*"): add_run(p,c[1:-1],False,True,10)
            else: add_run(p,c,False,False,10)
    i+=1
# Document metadata
doc.core_properties.title=title
doc.core_properties.author="Mohammed Ghaleb Alaosimi; Arfat Abdullah Alkamly; Omar Adel Al Hosn"
doc.core_properties.subject="Scoping review — PRISMA-ScR"
doc.save(OUT/"Arabic_Mobile_Wallet_Receipt_Scoping_Review_Internal.docx")
# Standalone author/title page
tp=Document(); ts=tp.sections[0]; ts.page_width=Inches(8.5); ts.page_height=Inches(11); ts.top_margin=Inches(.8); ts.left_margin=Inches(.8); ts.right_margin=Inches(.8)
p=tp.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.RIGHT; p.add_run().add_picture(str(LOGO),height=Cm(2.1))
p=tp.add_paragraph(); add_run(p,title,True,False,20,BLUE)
for name,email,orcid in authors:
    p=tp.add_paragraph(); add_run(p,name,True,False,11); add_run(p," — "+email+" — "+orcid,False,False,9)
p=tp.add_paragraph(); add_run(p,aff,False,False,9)
p=tp.add_paragraph(); add_run(p,"*Corresponding author: m.gh.alaosimi@gmail.com",False,False,9)
p=tp.add_paragraph(); add_run(p,"Acknowledgments",True,False,10,BLUE)
p=tp.add_paragraph(); add_run(p,ack,False,False,9)
tp.save(OUT/"Standalone_Title_Page.docx")
# PDF conversion using LibreOffice installed in runner
subprocess.run(["libreoffice","--headless","--convert-to","pdf","--outdir",str(OUT),str(OUT/"Arabic_Mobile_Wallet_Receipt_Scoping_Review_Internal.docx"),str(OUT/"Standalone_Title_Page.docx")],check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
# Machine-readable production QA; visual review is performed separately on rendered pages.
import hashlib
from pypdf import PdfReader
docx_path=OUT/"Arabic_Mobile_Wallet_Receipt_Scoping_Review_Internal.docx"
pdf_path=OUT/"Arabic_Mobile_Wallet_Receipt_Scoping_Review_Internal.pdf"
ref_numbers=sorted(set(re.findall(r"^\[(\d+)\]",raw,re.M)),key=int)
cite_numbers=sorted(set(int(n) for group in re.findall(r"\[([0-9,;\s–-]+)\]",raw) for n in re.findall(r"\d+",group)))
pdf=PdfReader(str(pdf_path))
qa=[
    "Production QA — Internal Al-Manar College copy",
    f"PDF pages: {len(pdf.pages)}",
    f"Unique bibliography entries: {len(ref_numbers)}",
    f"Unique in-text citation numbers: {len(cite_numbers)}",
    f"Reference numbers missing from citations: {sorted(set(map(int,ref_numbers))-set(cite_numbers))}",
    f"Citation numbers missing from bibliography: {sorted(set(cite_numbers)-set(map(int,ref_numbers)))}",
    f"Arabic abstract preserved: {('الملخص العربي' in raw and len(ar_match.group(1)) > 500)}",
    f"Official logo SHA-256: {hashlib.sha256(LOGO.read_bytes()).hexdigest()}",
    f"DOCX bytes: {docx_path.stat().st_size}",
    f"PDF bytes: {pdf_path.stat().st_size}",
    "Scope caveat: manuscript remains an evidence map; PRISMA-ScR searches/screening are not complete and no final included-study count is claimed.",
    "Visual page-by-page inspection: pending external rendered-page review."
]
(OUT/"QA_summary.txt").write_text("\n".join(qa)+"\n",encoding="utf-8")
print("OUTPUTS",*[p.name+":"+str(p.stat().st_size) for p in OUT.iterdir() if p.is_file()])

# Production script revision trigger.

# Build trigger: use the current workflow with python-docx and pypdf installed.
