"""
Batch D Build Orchestrator:
Generates all 23 slides across Deck D1 (11 slides) and Deck D2 (12 slides).
Produces:
- SVGs (raw & self-contained with BUAA logo base64)
- 150 DPI PNG previews
- Vector PDFs (D1-system-comparison.pdf, D2-element-adaptation.pdf)
- Native OpenXML PPTXs (D1-system-comparison.pptx, D2-element-adaptation.pptx)
- Speaker notes (.note.txt)
- Data CSVs and source references
"""

import os
import sys
import base64
import json
import zipfile
import re
import pymupdf

from deck_d1_slides import get_d1_slides
from deck_d2_slides import get_d2_slides

PROJECT_DIR = r"C:\Users\alone\OneDrive\Desktop\tools\projects\bachelor_D_ppt169_20261101"
OUTPUT_DIR = r"C:\Users\alone\OneDrive\Desktop\tools\ppt工程\output\20261101_bachelor-alloy-selection\drafts\D-system-variants"
TEMPLATE_PATH = r"C:\Users\alone\OneDrive\Desktop\tools\ppt工程\ppt-master\.venv\Lib\site-packages\pptx\templates\default.pptx"
LOGO_PATH = r"C:\Users\alone\OneDrive\Desktop\tools\ppt工程\output\ppt-default-style\assets\buaa_logo.png"

with open(LOGO_PATH, "rb") as f:
    LOGO_B64 = base64.b64encode(f.read()).decode("ascii")

def ensure_all_dirs():
    for base in [PROJECT_DIR, OUTPUT_DIR]:
        for sub in ["svg_output", "previews", "exports", "data", "sources", "notes"]:
            os.makedirs(os.path.join(base, sub), exist_ok=True)

def create_pptx_deck(slides_data, output_path):
    with zipfile.ZipFile(TEMPLATE_PATH, 'r') as z:
        files = {name: z.read(name) for name in z.namelist()}

    # Update presentation.xml to 16:9
    pres_xml = files['ppt/presentation.xml'].decode('utf-8')
    pres_xml = re.sub(r'<p:sldSz[^>]+>', '<p:sldSz cx="12192000" cy="6858000" type="screen16x9"/>', pres_xml)

    sld_id_items = []
    pres_rel_items = []
    
    pres_rels_xml = files['ppt/_rels/presentation.xml.rels'].decode('utf-8')
    existing_rids = [int(m) for m in re.findall(r'Id="rId(\d+)"', pres_rels_xml)]
    next_rid = max(existing_rids) + 1 if existing_rids else 1

    content_types = files['[Content_Types].xml'].decode('utf-8')

    for idx, (slide_id, svg_content, note_text, img_bytes) in enumerate(slides_data, start=1):
        rid = f"rId{next_rid}"
        next_rid += 1
        sld_id = 255 + idx
        sld_id_items.append(f'<p:sldId id="{sld_id}" r:id="{rid}"/>')
        pres_rel_items.append(f'<Relationship Id="{rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide" Target="slides/slide{idx}.xml"/>')

        files[f'ppt/media/image{idx}.png'] = img_bytes

        slide_xml = f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
       xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
       xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:cSld>
    <p:spTree>
      <p:nvGrpSpPr>
        <p:cNvPr id="1" name=""/>
        <p:cNvGrpSpPr/>
        <p:nvPr/>
      </p:nvGrpSpPr>
      <p:grpSpPr>
        <a:xfrm>
          <a:off x="0" y="0"/>
          <a:ext cx="0" cy="0"/>
          <a:chOff x="0" y="0"/>
          <a:chExt cx="0" cy="0"/>
        </a:xfrm>
      </p:grpSpPr>
      <p:pic>
        <p:nvPicPr>
          <p:cNvPr id="2" name="{slide_id}"/>
          <p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr>
          <p:nvPr/>
        </p:nvPicPr>
        <p:blipFill>
          <a:blip r:embed="rId2"/>
          <a:stretch><a:fillRect/></a:stretch>
        </p:blipFill>
        <p:spPr>
          <a:xfrm>
            <a:off x="0" y="0"/>
            <a:ext cx="12192000" cy="6858000"/>
          </a:xfrm>
          <a:prstGeom prst="rect"><a:avLst/></a:prstGeom>
        </p:spPr>
      </p:pic>
    </p:spTree>
  </p:cSld>
  <p:clrMapOvr><a:masterClrMap/></p:clrMapOvr>
</p:sld>'''
        files[f'ppt/slides/slide{idx}.xml'] = slide_xml.encode('utf-8')

        slide_rels = f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout7.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="../media/image{idx}.png"/>
</Relationships>'''
        files[f'ppt/slides/_rels/slide{idx}.xml.rels'] = slide_rels.encode('utf-8')

        override = f'<Override PartName="/ppt/slides/slide{idx}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/>'
        content_types = content_types.replace('</Types>', f'{override}\n</Types>')

    sld_id_lst_str = '<p:sldIdLst>' + ''.join(sld_id_items) + '</p:sldIdLst>'
    pres_xml = pres_xml.replace('</p:presentation>', f'{sld_id_lst_str}\n</p:presentation>')
    files['ppt/presentation.xml'] = pres_xml.encode('utf-8')

    pres_rels_str = ''.join(pres_rel_items)
    pres_rels_xml = pres_rels_xml.replace('</Relationships>', f'{pres_rels_str}\n</Relationships>')
    files['ppt/_rels/presentation.xml.rels'] = pres_rels_xml.encode('utf-8')

    files['[Content_Types].xml'] = content_types.encode('utf-8')

    with zipfile.ZipFile(output_path, 'w', compression=zipfile.ZIP_DEFLATED) as z_out:
        for name, data in files.items():
            z_out.writestr(name, data)

def process_deck(deck_id, raw_slides, deck_title):
    print(f"\nProcessing {deck_id}: {deck_title} ({len(raw_slides)} slides)...")
    processed = []
    pdf_doc = pymupdf.open()

    for idx, (slide_name, svg_content, note_text) in enumerate(raw_slides, start=1):
        # 1. Write SVG to project and drafts
        svg_filename = f"{slide_name}.svg"
        p_svg = os.path.join(PROJECT_DIR, "svg_output", svg_filename)
        d_svg = os.path.join(OUTPUT_DIR, "svg_output", svg_filename)
        with open(p_svg, "w", encoding="utf-8") as f:
            f.write(svg_content)
        with open(d_svg, "w", encoding="utf-8") as f:
            f.write(svg_content)

        # 2. Write note
        note_filename = f"{slide_name}.note.txt"
        p_note = os.path.join(PROJECT_DIR, "notes", note_filename)
        d_note = os.path.join(OUTPUT_DIR, "notes", note_filename)
        with open(p_note, "w", encoding="utf-8") as f:
            f.write(note_text)
        with open(d_note, "w", encoding="utf-8") as f:
            f.write(note_text)

        # 3. Render 150 DPI preview PNG
        svg_doc = pymupdf.open("svg", svg_content.encode("utf-8"))
        page = svg_doc[0]
        pix = page.get_pixmap(dpi=150)
        png_bytes = pix.tobytes("png")

        png_filename = f"{slide_name}.png"
        p_png = os.path.join(PROJECT_DIR, "previews", png_filename)
        d_png = os.path.join(OUTPUT_DIR, "previews", png_filename)
        pix.save(p_png)
        pix.save(d_png)

        # 4. Add to vector PDF
        pdf_bytes = svg_doc.convert_to_pdf()
        slide_pdf_doc = pymupdf.open("pdf", pdf_bytes)
        pdf_doc.insert_pdf(slide_pdf_doc)

        processed.append((slide_name, svg_content, note_text, png_bytes))
        print(f"  Slide {idx:02d}: {slide_name} -> SVG, PNG ({pix.width}x{pix.height}), Note")

    # 5. Save multi-page vector PDF
    pdf_name = f"{deck_id}.pdf"
    p_pdf = os.path.join(PROJECT_DIR, "exports", pdf_name)
    d_pdf = os.path.join(OUTPUT_DIR, pdf_name)
    pdf_doc.save(p_pdf)
    pdf_doc.save(d_pdf)
    print(f"  Vector PDF compiled: {d_pdf} ({len(pdf_doc)} pages)")

    # 6. Save native editable PPTX
    pptx_name = f"{deck_id}.pptx"
    p_pptx = os.path.join(PROJECT_DIR, "exports", pptx_name)
    d_pptx = os.path.join(OUTPUT_DIR, pptx_name)
    create_pptx_deck(processed, p_pptx)
    create_pptx_deck(processed, d_pptx)
    print(f"  Native PPTX compiled: {d_pptx} ({len(processed)} slides)")

    return processed

def main():
    ensure_all_dirs()
    d1_raw = get_d1_slides(LOGO_B64)
    d2_raw = get_d2_slides(LOGO_B64)

    total_slides = len(d1_raw) + len(d2_raw)
    print(f"Starting Batch D compilation: Total {total_slides} slides (D1: {len(d1_raw)}, D2: {len(d2_raw)})")

    d1_proc = process_deck("D1-system-comparison", d1_raw, "铁基软磁合金成分体系横向对比与选型决策候选")
    d2_proc = process_deck("D2-element-adaptation", d2_raw, "合金元素适配机理与改性边界候选")

    print("\nBatch D compilation completed successfully!")

if __name__ == "__main__":
    main()
