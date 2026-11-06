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

project_dir = r"C:\Users\alone\OneDrive\Desktop\tools\projects\bachelor_B_rev01"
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

# 3. Export PPTX
print("--- Step 3: Export PPTX ---")
exporter_script = os.path.join(scripts_dir, "svg_to_pptx.py")
res = subprocess.run([python_exe, exporter_script, project_dir, "--quick-generate"], env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
print("Exporter returncode:", res.returncode)
for line in res.stdout.splitlines():
    if any(k in line for k in ["[Done]", "[POSTFLIGHT]", "[PPTX]"]):
        print(" ", line)

# Find latest PPTX
exports_dir = os.path.join(project_dir, "exports")
pptx_files = [os.path.join(exports_dir, f) for f in os.listdir(exports_dir) if f.endswith(".pptx")]
pptx_files.sort(key=os.path.getmtime, reverse=True)
latest_pptx = pptx_files[0]
print("Latest PPTX:", latest_pptx)

# 4. Convert to PDF via COM
print("--- Step 4: Convert to PDF via PowerPoint COM ---")
pdf_path = os.path.join(exports_dir, "bachelor_B_rev01.pdf")
ps_script = f"""
$ppt = New-Object -ComObject PowerPoint.Application
$pres = $ppt.Presentations.Open('{latest_pptx}', -1, 0, 0)
$pres.SaveAs('{pdf_path}', 32)
$pres.Close()
$ppt.Quit()
[System.GC]::Collect()
[System.GC]::WaitForPendingFinalizers()
[System.Runtime.Interopservices.Marshal]::ReleaseComObject($ppt)
"""
res = subprocess.run(["powershell", "-NoProfile", "-Command", ps_script], capture_output=True, text=True)

# 5. Render previews via PyMuPDF
print("--- Step 5: Render Previews ---")
site_packages = r"C:\Users\alone\OneDrive\Desktop\tools\ppt工程\ppt-master\.venv\Lib\site-packages"
if site_packages not in sys.path:
    sys.path.insert(0, site_packages)
import fitz

previews_dir = os.path.join(project_dir, "previews")
delivery_previews_dir = r"C:\Users\alone\OneDrive\Desktop\tools\ppt工程\output\20261101_bachelor-alloy-selection\drafts\B-comparison\revision_01\previews"
os.makedirs(previews_dir, exist_ok=True)
os.makedirs(delivery_previews_dir, exist_ok=True)

doc = fitz.open(pdf_path)
zoom = 150.0 / 72.0
mat = fitz.Matrix(zoom, zoom)
for i, page in enumerate(doc):
    pix = page.get_pixmap(matrix=mat, alpha=False)
    pix.save(os.path.join(previews_dir, f"page_{i+1:02d}.png"))
    pix.save(os.path.join(delivery_previews_dir, f"page_{i+1:02d}.png"))
    print(f"  Rendered page_{i+1:02d}.png ({pix.width}x{pix.height})")
doc.close()
print("--- All pipeline steps finished successfully! ---")
