# -*- coding: utf-8 -*-
import pymupdf
import os

pdf_path = r"C:\Users\alone\OneDrive\Desktop\tools\ppt工程\output\周一汇报_反重力派单\04_博士论文材料选择与制粉路线\revision_01\MON-PPT-04_博士论文材料选择与制粉路线.pdf"
preview_dir = r"C:\Users\alone\OneDrive\Desktop\tools\ppt工程\output\周一汇报_反重力派单\04_博士论文材料选择与制粉路线\revision_01\previews"
os.makedirs(preview_dir, exist_ok=True)

doc = pymupdf.open(pdf_path)
print(f"Total slides in revision PDF: {len(doc)}")

for i in range(len(doc)):
    page = doc[i]
    pix = page.get_pixmap(dpi=150)
    out_file = os.path.join(preview_dir, f"slide_{i+1:02d}.png")
    pix.save(out_file)
    print(f"Rendered slide {i+1} -> {out_file} ({pix.width}x{pix.height})")

print("All slide previews for revision 01 generated successfully!")
