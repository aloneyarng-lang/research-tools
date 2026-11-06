import os
import sys

# Set up environment
os.environ["VIRTUAL_ENV"] = r"C:\Users\alone\OneDrive\Desktop\tools\ppt工程\ppt-master\.venv"
site_packages = r"C:\Users\alone\OneDrive\Desktop\tools\ppt工程\ppt-master\.venv\Lib\site-packages"
scripts_dir = r"C:\Users\alone\OneDrive\Desktop\tools\ppt工程\ppt-master\skills\ppt-master\scripts"
if site_packages not in sys.path:
    sys.path.insert(0, site_packages)
if scripts_dir not in sys.path:
    sys.path.insert(0, scripts_dir)

# Test PIL
try:
    from PIL import Image
    logo_path = r"C:\Users\alone\OneDrive\Desktop\tools\projects\bachelor_B_rev01\images\buaa_logo.png"
    im = Image.open(logo_path)
    im.verify()
    print("PIL open logo SUCCESS:", im.format, im.size)
except Exception as e:
    print("PIL open logo FAILED:", e)

# Test svg_quality_checker
from svg_quality_checker import check_directory
report = check_directory(r"C:\Users\alone\OneDrive\Desktop\tools\projects\bachelor_B_rev01", stage="final", quick_generate=True, canonical_authoring=True)
print("Checker total files:", report.get("summary", {}).get("total"))
print("Passed:", report.get("summary", {}).get("passed"))
for f in report.get("files", []):
    print(f["file"], f["status"])
    for issue in f.get("issues", []):
        if issue.get("severity") in ["error", "warning"]:
            print("  ", issue.get("severity"), issue.get("message")[:120])
