# -*- coding: utf-8 -*-
with open(r"c:\Users\alone\OneDrive\Desktop\tools\ppt工程\ppt-master\dissertation_summary.txt", "r", encoding="utf-8") as f:
    text = f.read()

idx3 = text.find("第三章")
idx4 = text.find("第四章")
ch3_text = text[idx3:idx4]

with open(r"c:\Users\alone\OneDrive\Desktop\tools\ppt工程\ppt-master\ch3_extracted.txt", "w", encoding="utf-8") as out:
    out.write(ch3_text)

print("Chapter 3 extracted, length:", len(ch3_text))
