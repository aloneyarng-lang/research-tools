import sys
sys.path.insert(0, r"C:\Users\alone\OneDrive\Desktop\tools\ppt工程\ppt-master\.venv\Lib\site-packages")
import fitz

svg_path = r"C:\Users\alone\OneDrive\Desktop\tools\projects\bachelor_B_rev01\svg_output\slide_01.svg"
try:
    doc = fitz.open(svg_path)
    print("PyMuPDF opened SVG successfully! Pages:", len(doc), "rect:", doc[0].rect)
    pix = doc[0].get_pixmap(dpi=150)
    print("Pixmap size:", pix.width, pix.height)
except Exception as e:
    print("Error opening SVG:", e)
