# -*- coding: utf-8 -*-
import sys
import os
import pymupdf

pdf_path = r"C:\Users\alone\OneDrive\Desktop\materia\文献库\papers\buaa课题组\11脉冲放电法制备Fe基非晶合金及性能研究-刘车凯博士论文.pdf"
doc = pymupdf.open(pdf_path)
print(f"Total pages: {len(doc)}")

# 1. Inspect Section 2.1 (around page 53 / printed page 35)
print("="*60)
print("SECTION 2.1 INSPECTION")
print("="*60)
for p in range(50, 56):
    text = doc[p].get_text()
    if "2.1" in text or "原材料" in text or "1K101" in text or "设备" in text:
        print(f"--- Page {p+1} (printed ~{p-17}) ---")
        for line in text.splitlines():
            if any(k in line for k in ["2.1", "1K101", "1K107", "硅钢", "原料", "纯度", "厚度", "纯铁", "工业"]):
                print("  ", line.strip())

# 2. Inspect Chapter 3 text & selection rationale (Fe85P9C2B2Si2)
print("="*60)
print("CHAPTER 3 INSPECTION")
print("="*60)
for p in range(58, 88):
    text = doc[p].get_text()
    if "Fe85" in text or "3.2" in text or "模型" in text or "配方" in text or "Fe85P9" in text:
        print(f"--- Page {p+1} (printed ~{p-17}) ---")
        for line in text.splitlines():
            if any(k in line for k in ["Fe85", "Fe85P9C2B2Si2", "成分", "选择", "电极", "介质", "电压", "电容", "能量", "单脉冲", "3.2", "3.1", "XRD"]):
                print("  ", line.strip())

# 3. Inspect Chapter 4 (Continuous ribbon spark erosion)
print("="*60)
print("CHAPTER 4 INSPECTION")
print("="*60)
for p in range(85, 120):
    text = doc[p].get_text()
    if "4.1" in text or "4.2" in text or "4.3" in text or "4.4" in text or "连续" in text or "带材" in text:
        print(f"--- Page {p+1} (printed ~{p-17}) ---")
        for line in text.splitlines():
            if any(k in line for k in ["4.1", "4.2", "4.3", "4.4", "4.5", "连续", "带材", "厚度", "1K101", "Fe78Si9B13", "电极", "介质", "煤油", "乙醇", "水", "微米", "单脉冲"]):
                print("  ", line.strip())

# 4. Inspect Chapter 5 (Magnetic powder core)
print("="*60)
print("CHAPTER 5 INSPECTION")
print("="*60)
for p in range(115, 150):
    text = doc[p].get_text()
    if "5.1" in text or "5.2" in text or "5.3" in text or "磁粉芯" in text:
        print(f"--- Page {p+1} (printed ~{p-17}) ---")
        for line in text.splitlines():
            if any(k in line for k in ["5.1", "5.2", "5.3", "5.4", "磁粉芯", "包覆", "绝缘", "退火", "损耗", "磁导率", "饱和磁化", "Hc", "Ms", "Pcv"]):
                print("  ", line.strip())
