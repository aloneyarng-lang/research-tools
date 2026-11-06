import os
import sys

site_packages = r"C:\Users\alone\OneDrive\Desktop\tools\ppt工程\ppt-master\.venv\Lib\site-packages"
if site_packages not in sys.path:
    sys.path.insert(0, site_packages)

import subprocess
import fitz # PyMuPDF

pptx_path = r"C:\Users\alone\OneDrive\Desktop\tools\projects\bachelor_B_rev01\exports\bachelor_B_rev01_20261101_111540.pptx"
pdf_path = r"C:\Users\alone\OneDrive\Desktop\tools\projects\bachelor_B_rev01\exports\bachelor_B_rev01.pdf"
previews_dir = r"C:\Users\alone\OneDrive\Desktop\tools\projects\bachelor_B_rev01\previews"
delivery_previews_dir = r"C:\Users\alone\OneDrive\Desktop\tools\ppt工程\output\20261101_bachelor-alloy-selection\drafts\B-comparison\revision_01\previews"

os.makedirs(previews_dir, exist_ok=True)
os.makedirs(delivery_previews_dir, exist_ok=True)

# Convert PPTX to PDF via PowerPoint COM
ps_script = f"""
$ppt = New-Object -ComObject PowerPoint.Application
$pres = $ppt.Presentations.Open('{pptx_path}', -1, 0, 0)
$pres.SaveAs('{pdf_path}', 32)
$pres.Close()
$ppt.Quit()
[System.GC]::Collect()
[System.GC]::WaitForPendingFinalizers()
[System.Runtime.Interopservices.Marshal]::ReleaseComObject($ppt)
"""

print("Converting PPTX to PDF via PowerPoint COM...")
res = subprocess.run(["powershell", "-NoProfile", "-Command", ps_script], capture_output=True, text=True)
print("COM STDOUT:", res.stdout)
print("COM STDERR:", res.stderr)

if os.path.exists(pdf_path):
    print(f"PDF generated successfully: {pdf_path} (size: {os.path.getsize(pdf_path)} bytes)")
    doc = fitz.open(pdf_path)
    print(f"Total pages in PDF: {len(doc)}")
    
    # Render at 150 DPI (zoom = 150/72 = 2.0833) -> 2000x1125 px
    zoom = 150.0 / 72.0
    mat = fitz.Matrix(zoom, zoom)
    
    for i, page in enumerate(doc):
        pix = page.get_pixmap(matrix=mat, alpha=False)
        out_png = os.path.join(previews_dir, f"page_{i+1:02d}.png")
        pix.save(out_png)
        out_delivery_png = os.path.join(delivery_previews_dir, f"page_{i+1:02d}.png")
        pix.save(out_delivery_png)
        print(f"Saved preview page_{i+1:02d}.png ({pix.width}x{pix.height})")
    doc.close()
else:
    print("PDF generation failed!")
