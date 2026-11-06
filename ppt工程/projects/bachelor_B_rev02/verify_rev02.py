import os
import sys
import subprocess

if sys.stdout.encoding.lower() != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

venv = r"C:\Users\alone\OneDrive\Desktop\tools\ppt工程\ppt-master\.venv"
env = os.environ.copy()
env["VIRTUAL_ENV"] = venv
env["PYTHONPATH"] = (
    r"C:\Users\alone\OneDrive\Desktop\tools\ppt工程\ppt-master\.venv\Lib\site-packages;"
    r"C:\Users\alone\OneDrive\Desktop\tools\ppt工程\ppt-master\skills\ppt-master\scripts"
)
python_exe = r"C:\Program Files\Python311\python.exe"

project_dir = r"C:\Users\alone\OneDrive\Desktop\tools\projects\bachelor_B_rev02"
scripts_dir = r"C:\Users\alone\OneDrive\Desktop\tools\ppt工程\ppt-master\skills\ppt-master\scripts"

# 1. Compact styles
print("--- Step 1: Compact SVG styles ---")
compact_script = os.path.join(scripts_dir, "compact_svg_styles.py")
res = subprocess.run([python_exe, compact_script, os.path.join(project_dir, "svg_output"), "--inplace"], env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
print("Compact:", res.returncode, res.stdout.strip())

# 2. Quality Checker
print("--- Step 2: Quality Checker ---")
checker_script = os.path.join(scripts_dir, "svg_quality_checker.py")
res = subprocess.run([python_exe, checker_script, project_dir, "--quick-generate", "--canonical-authoring", "--stage", "final", "--json"], env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
print("Checker returncode:", res.returncode)
for line in res.stdout.splitlines():
    if any(k in line for k in ["[OK]", "[WARN]", "[ERROR]", "Total files:", "Passed:"]):
        print(" ", line)
