# -*- coding: utf-8 -*-
"""
Export Multi-page PDFs and High-Resolution PNG Previews using PyMuPDF.
Also updates SVGs with embedded base64 BUAA logo for seamless vector rendering.
"""

import os
import base64
import pymupdf

def main():
    base_dir = r"C:\Users\alone\OneDrive\Desktop\tools\ppt工程\output\20261101_bachelor-alloy-selection\drafts\F-evidence-charts"
    svg_dir = os.path.join(base_dir, "svg_output")
    prev_dir = os.path.join(base_dir, "previews")
    f1_dir = os.path.join(base_dir, "F1-powder-evidence")
    f2_dir = os.path.join(base_dir, "F2-core-loss-evidence")
    f1_prev_dir = os.path.join(f1_dir, "previews")
    f2_prev_dir = os.path.join(f2_dir, "previews")
    proj_dir = r"C:\Users\alone\OneDrive\Desktop\tools\projects\bachelor_F_ppt169_20261101\svg_output"

    os.makedirs(prev_dir, exist_ok=True)
    os.makedirs(f1_prev_dir, exist_ok=True)
    os.makedirs(f2_prev_dir, exist_ok=True)

    # Read BUAA logo and encode base64
    logo_path = r"C:\Users\alone\OneDrive\Desktop\tools\ppt工程\output\ppt-default-style\assets\buaa_logo.png"
    with open(logo_path, "rb") as f:
        logo_b64 = base64.b64encode(f.read()).decode("ascii")
    logo_data_uri = f"data:image/png;base64,{logo_b64}"

    svg_files = sorted([f for f in os.listdir(svg_dir) if f.endswith(".svg")])
    print(f"Found {len(svg_files)} SVG files to process.")

    pdf_f1 = pymupdf.open()
    pdf_f2 = pymupdf.open()
    pdf_all = pymupdf.open()

    for idx, fname in enumerate(svg_files):
        svg_path = os.path.join(svg_dir, fname)
        with open(svg_path, "r", encoding="utf-8") as f:
            svg_text = f.read()

        # Inject base64 logo for flawless standalone rendering without file dependency
        svg_self_contained = svg_text.replace('href="../images/buaa_logo.png"', f'href="{logo_data_uri}"')

        # Overwrite in project, output, and subdeck directories
        with open(svg_path, "w", encoding="utf-8") as f:
            f.write(svg_self_contained)
        proj_svg_path = os.path.join(proj_dir, fname)
        if os.path.exists(os.path.dirname(proj_svg_path)):
            with open(proj_svg_path, "w", encoding="utf-8") as f:
                f.write(svg_self_contained)

        # Also update in subdeck
        if idx < 12:
            with open(os.path.join(f1_dir, fname), "w", encoding="utf-8") as f:
                f.write(svg_self_contained)
        else:
            with open(os.path.join(f2_dir, fname), "w", encoding="utf-8") as f:
                f.write(svg_self_contained)

        # Convert SVG to PDF page
        svg_bytes = svg_self_contained.encode("utf-8")
        svg_doc = pymupdf.open("svg", svg_bytes)
        pdf_bytes = svg_doc.convert_to_pdf()
        page_doc = pymupdf.open("pdf", pdf_bytes)

        # Append to PDF collections
        pdf_all.insert_pdf(page_doc)
        if idx < 12:
            pdf_f1.insert_pdf(page_doc)
        else:
            pdf_f2.insert_pdf(page_doc)

        # Generate High-Res PNG preview (150 dpi: 2667 x 1500)
        png_name = fname.replace(".svg", ".png")
        png_path = os.path.join(prev_dir, png_name)
        pix = svg_doc[0].get_pixmap(dpi=150)
        pix.save(png_path)

        if idx < 12:
            pix.save(os.path.join(f1_prev_dir, png_name))
        else:
            pix.save(os.path.join(f2_prev_dir, png_name))

        print(f"Processed [{idx+1:02d}/24]: {png_name}")

    # Save Multi-page PDFs
    f1_pdf_path = os.path.join(base_dir, "F1_powder_evidence_deck.pdf")
    f2_pdf_path = os.path.join(base_dir, "F2_core_loss_evidence_deck.pdf")
    all_pdf_path = os.path.join(base_dir, "Batch_F_all_evidence_charts.pdf")

    pdf_f1.save(f1_pdf_path)
    pdf_f2.save(f2_pdf_path)
    pdf_all.save(all_pdf_path)

    # Also copy to subdeck folders
    pdf_f1.save(os.path.join(f1_dir, "F1_powder_evidence_deck.pdf"))
    pdf_f2.save(os.path.join(f2_dir, "F2_core_loss_evidence_deck.pdf"))

    print("\nPDF Exports Completed:")
    print(f"1. F1 Deck: {f1_pdf_path} (12 pages)")
    print(f"2. F2 Deck: {f2_pdf_path} (12 pages)")
    print(f"3. All Combined: {all_pdf_path} (24 pages)")

if __name__ == "__main__":
    main()
