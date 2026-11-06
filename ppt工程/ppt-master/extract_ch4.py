# -*- coding: utf-8 -*-
with open(r"c:\Users\alone\OneDrive\Desktop\tools\ppt工程\ppt-master\dissertation_summary.txt", "r", encoding="utf-8") as f:
    text = f.read()

# Let's find sections around Chapter 4
idx4 = text.find("第四章")
print(f"Index of Chapter 4: {idx4}")
ch4_text = text[idx4:idx4+25000]

with open(r"c:\Users\alone\OneDrive\Desktop\tools\ppt工程\ppt-master\ch4_extracted.txt", "w", encoding="utf-8") as out:
    out.write(ch4_text)

print("Chapter 4 extracted, length:", len(ch4_text))
