import json
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

with open(r"C:\Users\alone\OneDrive\Desktop\tools\projects\bachelor_B_rev01\validation\svg_quality_report.json", encoding="utf-8") as f:
    report = json.load(f)

for file_entry in report.get("files", []):
    print("=== File:", file_entry.get("file"), "===")
    for err in file_entry.get("errors", []):
        print("  [ERROR]:", err)
    for warn in file_entry.get("warnings", []):
        print("  [WARN]:", warn)
