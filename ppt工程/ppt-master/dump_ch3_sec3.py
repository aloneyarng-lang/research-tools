# -*- coding: utf-8 -*-
with open(r"c:\Users\alone\OneDrive\Desktop\tools\ppt工程\ppt-master\ch3_extracted.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

with open(r"c:\Users\alone\OneDrive\Desktop\tools\ppt工程\ppt-master\ch3_section3.txt", "w", encoding="utf-8") as out:
    for i in range(280, min(500, len(lines))):
        out.write(lines[i])

print("Written ch3_section3.txt")
