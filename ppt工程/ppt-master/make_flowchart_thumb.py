# -*- coding: utf-8 -*-
from PIL import Image

im = Image.open(r'c:\Users\alone\OneDrive\Desktop\tools\ppt工程\input\fe-soft-magnetic-composition-research\Fe基非晶合金条带制粉及性能检测.png')
# save thumbnail to check
im.thumbnail((800, 1000))
im.save(r'c:\Users\alone\OneDrive\Desktop\tools\ppt工程\ppt-master\extracted_figures\flowchart_thumb.png')
print("Thumb saved")
