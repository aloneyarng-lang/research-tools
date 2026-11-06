# -*- coding: utf-8 -*-
with open(r"c:\Users\alone\OneDrive\Desktop\tools\ppt工程\ppt-master\dissertation_summary.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

def print_section(start_kw, end_kw=None, max_lines=120):
    recording = False
    count = 0
    print(f"=== SEARCH: {start_kw} ===")
    for idx, line in enumerate(lines):
        if start_kw in line and not recording:
            recording = True
            print(f"--- Found at line {idx+1} ---")
        if recording:
            print(line.rstrip())
            count += 1
            if count >= max_lines or (end_kw and end_kw in line and count > 5):
                break

# Let's inspect:
# 1. 2.1 table and text (raw materials, ribbons, equipment)
print_section("2.1 实验原料和设备", "2.2 实验制备过程")

# 2. Chapter 3: Fe85P9C2B2Si2 rationale, preparation of ribbon/rod electrode, spark erosion in kerosene/ethanol/water, voltage/capacitance/discharge energy, multi-ring crater model, element infiltration
print_section("3.2 FePCBSi", "3.3")
print_section("3.3 ", "3.4")

# 3. Chapter 4: Continuous ribbon spark erosion: 1K101, ribbon thickness, feed rate, electrode materials, dielectric, discharge parameters, particle size vs pulse energy, yield, cooling rate
print_section("第四章", "4.2")
print_section("4.2", "4.3")
print_section("4.3", "4.4")
print_section("4.4", "4.5")
print_section("4.5", "4.6")

# 4. Chapter 5: powder cores, annealing, permeability, loss, DC bias
print_section("第五章", "5.2")
print_section("5.2", "5.3")
print_section("5.3", "5.4")
print_section("5.4", "5.5")
