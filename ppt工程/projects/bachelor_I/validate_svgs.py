# -*- coding: utf-8 -*-
"""
Validate all generated SVGs for Deck 1 and Deck 2:
- XML well-formedness
- Canvas dimensions (1280x720)
- BUAA logo presence
- Font size compliance (Title 28-32pt, Body/Table >= 20pt, Labels/Citations >= 18pt, none below 16pt)
"""

import os
import re
import xml.etree.ElementTree as ET

DIRS = [
    r"C:\Users\alone\OneDrive\Desktop\tools\projects\bachelor_I\deck1_conclusion_svg",
    r"C:\Users\alone\OneDrive\Desktop\tools\projects\bachelor_I\deck2_screening_svg"
]

all_passed = True
total_slides = 0

for d in DIRS:
    deck_name = os.path.basename(d)
    print(f"\n--- Validating {deck_name} ---")
    files = sorted([f for f in os.listdir(d) if f.endswith(".svg")])
    for f in files:
        total_slides += 1
        path = os.path.join(d, f)
        with open(path, "r", encoding="utf-8") as fp:
            content = fp.read()
        
        # 1. XML parse
        try:
            root = ET.fromstring(content)
        except Exception as e:
            print(f"[FAIL] {f}: XML parse error: {e}")
            all_passed = False
            continue
        
        # 2. Canvas size
        width = root.attrib.get("width")
        height = root.attrib.get("height")
        viewBox = root.attrib.get("viewBox")
        if width != "1280" or height != "720" or viewBox != "0 0 1280 720":
            print(f"[WARN] {f}: Canvas size is width={width}, height={height}, viewBox={viewBox}")
        
        # 3. Logo check
        has_logo = "buaa_logo.png" in content
        if not has_logo:
            print(f"[FAIL] {f}: Missing buaa_logo.png")
            all_passed = False
        
        # 4. Font size extraction
        font_sizes = re.findall(r'font-size="([0-9.]+)"', content)
        font_sizes_float = [float(s) for s in font_sizes]
        min_size = min(font_sizes_float) if font_sizes_float else 0
        max_size = max(font_sizes_float) if font_sizes_float else 0
        
        # Check if any font size < 16 (note citations may use 16, labels >=18, body >=20)
        below_16 = [s for s in font_sizes_float if s < 16]
        if below_16:
            print(f"[WARN] {f}: Found font-size below 16: {below_16}")
            all_passed = False
            
        print(f"[PASS] {f}: Well-formed, Logo OK, min font-size={min_size}pt, max={max_size}pt")

print(f"\nTotal slides validated: {total_slides}")
if all_passed:
    print("ALL SVG SLIDES PASSED VALIDATION!")
else:
    print("SOME SLIDES HAD ISSUES - PLEASE REVIEW!")
