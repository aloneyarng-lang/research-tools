# -*- coding: utf-8 -*-
import pymupdf
import os
from PIL import Image

pdf_path = r"C:\Users\alone\OneDrive\Desktop\materia\文献库\papers\buaa课题组\11脉冲放电法制备Fe基非晶合金及性能研究-刘车凯博士论文.pdf"
doc = pymupdf.open(pdf_path)

out_dir = r"c:\Users\alone\OneDrive\Desktop\tools\ppt工程\ppt-master\extracted_figures"

page90 = doc[89] # doc[89] is page 90
for img_info in page90.get_images():
    xref = img_info[0]
    base_image = doc.extract_image(xref)
    image_bytes = base_image["image"]
    image_ext = base_image["ext"]
    img_name = f"page90_xref_{xref}.{image_ext}"
    with open(os.path.join(out_dir, img_name), "wb") as f:
        f.write(image_bytes)
    print(f"Extracted image {img_name}: {base_image['width']}x{base_image['height']}")
