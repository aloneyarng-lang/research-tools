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

target = r"C:\Users\alone\OneDrive\Desktop\tools\projects\bachelor_B_rev01"
checker = r"C:\Users\alone\OneDrive\Desktop\tools\ppt工程\ppt-master\skills\ppt-master\scripts\svg_quality_checker.py"
cmd = [r"C:\Program Files\Python311\python.exe", checker, target, "--quick-generate", "--canonical-authoring", "--stage", "final", "--json"]

res = subprocess.run(cmd, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
print("STDOUT:\n", res.stdout)
if res.stderr:
    print("STDERR:\n", res.stderr)
print("RETURNCODE:", res.returncode)
