# -*- coding: utf-8 -*-
import pymupdf

pdf_path = r"C:\Users\alone\OneDrive\Desktop\materia\文献库\papers\buaa课题组\11脉冲放电法制备Fe基非晶合金及性能研究-刘车凯博士论文.pdf"
doc = pymupdf.open(pdf_path)

with open(r"c:\Users\alone\OneDrive\Desktop\tools\ppt工程\ppt-master\thesis_cover_info.txt", "w", encoding="utf-8") as out:
    for i in range(10):
        out.write(f"\n=== Page {i+1} ===\n")
        out.write(doc[i].get_text())
    
    out.write("\n=== Page 126 (Fig 95 text) ===\n")
    out.write(doc[125].get_text())

print("Cover info extracted.")
