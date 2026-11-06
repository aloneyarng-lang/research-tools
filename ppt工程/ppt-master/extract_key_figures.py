# -*- coding: utf-8 -*-
import pymupdf
import os

pdf_path = r"C:\Users\alone\OneDrive\Desktop\materia\文献库\papers\buaa课题组\11脉冲放电法制备Fe基非晶合金及性能研究-刘车凯博士论文.pdf"
doc = pymupdf.open(pdf_path)

out_dir = r"c:\Users\alone\OneDrive\Desktop\tools\ppt工程\ppt-master\extracted_figures"
os.makedirs(out_dir, exist_ok=True)

# Find images on page 90 (doc[89]) or page 91 (doc[90])
for p in range(88, 106):
    page = doc[p]
    text = page.get_text()
    if "图52" in text or "图54" in text or "图65" in text or "图67" in text or "图70" in text:
        print(f"Page {p+1} has key figure text!")
        # let's render the page as high-res PNG or extract image
        pix = page.get_pixmap(dpi=200)
        pix.save(os.path.join(out_dir, f"page_{p+1}.png"))
        print(f"Rendered page {p+1}.png")
