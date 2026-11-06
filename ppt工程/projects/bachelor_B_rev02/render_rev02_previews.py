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

# Export working PPTX inside projects/ for preview rendering
print("Exporting working PPTX for preview generation...")
exporter_script = os.path.join(scripts_dir, "svg_to_pptx.py")
res = subprocess.run([python_exe, exporter_script, project_dir, "--quick-generate"], env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
print("Exporter returncode:", res.returncode)

exports_dir = os.path.join(project_dir, "exports")
pptx_files = [os.path.join(exports_dir, f) for f in os.listdir(exports_dir) if f.endswith(".pptx")]
pptx_files.sort(key=os.path.getmtime, reverse=True)
latest_pptx = pptx_files[0]
pdf_path = os.path.join(exports_dir, "bachelor_B_rev02.pdf")

print("Rendering PDF via PowerPoint COM...")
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

# PyMuPDF render previews
site_packages = r"C:\Users\alone\OneDrive\Desktop\tools\ppt工程\ppt-master\.venv\Lib\site-packages"
if site_packages not in sys.path:
    sys.path.insert(0, site_packages)
import fitz

previews_dir = os.path.join(project_dir, "previews")
delivery_previews_dir = r"C:\Users\alone\OneDrive\Desktop\tools\ppt工程\output\20261101_bachelor-alloy-selection\drafts\B-comparison\revision_02\previews"
os.makedirs(previews_dir, exist_ok=True)
os.makedirs(delivery_previews_dir, exist_ok=True)

doc = fitz.open(pdf_path)
zoom = 150.0 / 72.0
mat = fitz.Matrix(zoom, zoom)
for i, page in enumerate(doc):
    pix = page.get_pixmap(matrix=mat, alpha=False)
    pix.save(os.path.join(previews_dir, f"page_{i+1:02d}.png"))
    pix.save(os.path.join(delivery_previews_dir, f"page_{i+1:02d}.png"))
    print(f"Rendered page_{i+1:02d}.png ({pix.width}x{pix.height})")
doc.close()
print("Preview rendering finished!")
