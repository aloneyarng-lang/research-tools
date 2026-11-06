# -*- coding: utf-8 -*-
with open(r"c:\Users\alone\OneDrive\Desktop\tools\ppt工程\ppt-master\dissertation_summary.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

out = open(r"c:\Users\alone\OneDrive\Desktop\tools\ppt工程\ppt-master\details_output.txt", "w", encoding="utf-8")

def print_section(start_kw, end_kw=None, max_lines=120):
    recording = False
    count = 0
    out.write(f"\n{'='*50}\nSEARCH: {start_kw}\n{'='*50}\n")
    for idx, line in enumerate(lines):
        if start_kw in line and not recording:
            recording = True
            out.write(f"--- Found at line {idx+1} ---\n")
        if recording:
            out.write(line)
            count += 1
            if count >= max_lines or (end_kw and end_kw in line and count > 5):
                break

print_section("2.1 实验原料和设备", "2.2 实验制备过程", max_lines=80)
print_section("2.2 实验制备过程", "2.3 结构与性能测试方法", max_lines=80)
print_section("3.1 引言", "3.2", max_lines=60)
print_section("3.2 FePCBSi", "3.3", max_lines=120)
print_section("3.3 脉冲放电制备", "3.4", max_lines=120)
print_section("3.4 ", "3.5", max_lines=120)
print_section("第四章", "4.2", max_lines=100)
print_section("4.2", "4.3", max_lines=100)
print_section("4.3", "4.4", max_lines=100)
print_section("4.4", "4.5", max_lines=120)
print_section("4.5", "4.6", max_lines=100)
print_section("4.6 本章小结", "第五章", max_lines=60)
print_section("第五章", "5.2", max_lines=80)
print_section("5.2", "5.3", max_lines=80)
print_section("5.3", "5.4", max_lines=80)
print_section("5.4", "5.5", max_lines=80)
print_section("5.5 本章小结", "第六章", max_lines=60)

out.close()
print("Done writing details_output.txt")
