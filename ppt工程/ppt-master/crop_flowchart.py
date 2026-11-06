# -*- coding: utf-8 -*-
from PIL import Image

im = Image.open(r'c:\Users\alone\OneDrive\Desktop\tools\ppt工程\input\fe-soft-magnetic-composition-research\Fe基非晶合金条带制粉及性能检测.png')
w, h = im.size
print("Width:", w, "Height:", h)

# Crop into 4 vertical sections
h_step = h // 4
for i in range(4):
    crop_box = (0, i*h_step, w, (i+1)*h_step)
    cropped = im.crop(crop_box)
    cropped.save(rf"c:\Users\alone\OneDrive\Desktop\tools\ppt工程\ppt-master\extracted_figures\flowchart_part_{i+1}.png")
    print(f"Saved part {i+1}")
