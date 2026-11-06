import os
import sys
import subprocess

venv = r"C:\Users\alone\OneDrive\Desktop\tools\ppt工程\ppt-master\.venv"
env = os.environ.copy()
env["VIRTUAL_ENV"] = venv
env["PYTHONPATH"] = (
    r"C:\Users\alone\OneDrive\Desktop\tools\ppt工程\ppt-master\.venv\Lib\site-packages;"
    r"C:\Users\alone\OneDrive\Desktop\tools\ppt工程\ppt-master\skills\ppt-master\scripts"
)

target = r"C:\Users\alone\OneDrive\Desktop\tools\projects\bachelor_B_rev01\svg_output"
script = r"C:\Users\alone\OneDrive\Desktop\tools\ppt工程\ppt-master\skills\ppt-master\scripts\compact_svg_styles.py"
cmd = [r"C:\Program Files\Python311\python.exe", script, target, "--inplace"]

res = subprocess.run(cmd, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
print("STDOUT:\n", res.stdout)
print("STDERR:\n", res.stderr)
print("RETURNCODE:", res.returncode)
