# -*- coding: utf-8 -*-
import sys
import os
import pymupdf

pdf_path = r"C:\Users\alone\OneDrive\Desktop\materia\文献库\papers\buaa课题组\11脉冲放电法制备Fe基非晶合金及性能研究-刘车凯博士论文.pdf"
doc = pymupdf.open(pdf_path)

out_path = r"c:\Users\alone\OneDrive\Desktop\tools\ppt工程\ppt-master\dissertation_summary.txt"

with open(out_path, "w", encoding="utf-8") as out:
    out.write(f"Total pages: {len(doc)}\n\n")

    # 1. Page 50 - 58 (Chapter 2)
    out.write("="*60 + "\nCHAPTER 2: 实验材料与方法 (Pages 50-58)\n" + "="*60 + "\n")
    for p in range(50, 58):
        out.write(f"\n--- Page {p+1} (printed ~{p-17}) ---\n")
        out.write(doc[p].get_text())

    # 2. Page 59 - 85 (Chapter 3: Fe85P9C2B2Si2 & spark erosion)
    out.write("\n" + "="*60 + "\nCHAPTER 3: 火花放电模型与Fe85 (Pages 59-85)\n" + "="*60 + "\n")
    for p in range(58, 86):
        out.write(f"\n--- Page {p+1} (printed ~{p-17}) ---\n")
        out.write(doc[p].get_text())

    # 3. Page 86 - 125 (Chapter 4: Continuous ribbon spark erosion)
    out.write("\n" + "="*60 + "\nCHAPTER 4: 连续带材火花放电制粉 (Pages 86-125)\n" + "="*60 + "\n")
    for p in range(85, 125):
        out.write(f"\n--- Page {p+1} (printed ~{p-17}) ---\n")
        out.write(doc[p].get_text())

    # 4. Page 125 - 155 (Chapter 5: Magnetic powder core & conclusion)
    out.write("\n" + "="*60 + "\nCHAPTER 5: 磁粉芯及结论 (Pages 125-155)\n" + "="*60 + "\n")
    for p in range(124, 155):
        out.write(f"\n--- Page {p+1} (printed ~{p-17}) ---\n")
        out.write(doc[p].get_text())

print("Extracted to dissertation_summary.txt successfully!")
