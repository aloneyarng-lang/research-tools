# -*- coding: utf-8 -*-
with open(r"c:\Users\alone\OneDrive\Desktop\tools\ppt工程\ppt-master\ch3_extracted.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

for idx, line in enumerate(lines):
    if any(h in line for h in ["3.3", "3.4", "3.5", "煤油", "乙醇", "水", "单脉冲", "电压", "电容", "微米", "放电"]):
        if any(h in line for h in ["3.3", "3.4", "3.5", "装置", "电极", "参数", "介质"]):
            print(f"L{idx+1}: {line.strip()}")
