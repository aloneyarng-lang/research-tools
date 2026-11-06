# -*- coding: utf-8 -*-
with open(r"c:\Users\alone\OneDrive\Desktop\tools\ppt工程\ppt-master\dissertation_summary.txt", "r", encoding="utf-8") as f:
    text = f.read()

idx5 = text.find("第五章")
print(f"Index of Chapter 5: {idx5}")
ch5_text = text[idx5:idx5+30000]

with open(r"c:\Users\alone\OneDrive\Desktop\tools\ppt工程\ppt-master\ch5_extracted.txt", "w", encoding="utf-8") as out:
    out.write(ch5_text)

print("Chapter 5 extracted, length:", len(ch5_text))
