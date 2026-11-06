import sys
import os
import re
import base64
from pathlib import Path
import fitz
from pptx_to_svg.converter import convert_pptx_to_svg

sys.stdout.reconfigure(encoding='utf-8')

pptx_path = Path('output/周一汇报_反重力派单/03_各牌号定量性能与数据可比性/revision_01/MON-PPT-03_各牌号定量性能与数据可比性.pptx')
out_dir = Path('output/周一汇报_反重力派单/03_各牌号定量性能与数据可比性/revision_01')
preview_dir = out_dir / 'preview_slides'
preview_dir.mkdir(parents=True, exist_ok=True)
pdf_path = out_dir / 'MON-PPT-03_各牌号定量性能与数据可比性.pdf'
temp_dir = out_dir / 'svg_temp'

print("Converting PPTX to SVG artifacts...")
res = convert_pptx_to_svg(pptx_path, temp_dir)
print(f"Total slides converted: {len(res.slides)}")

merged_pdf = fitz.open()

for slide_art in res.slides:
    idx = slide_art.index
    svg_str = slide_art.svg
    
    # Replace ../images/<name> with base64 data URI
    for media_name, media_bytes in slide_art.media_files.items():
        b64 = base64.b64encode(media_bytes).decode('ascii')
        data_uri = f"data:image/png;base64,{b64}"
        svg_str = svg_str.replace(f'href="../images/{media_name}"', f'href="{data_uri}"')
        svg_str = svg_str.replace(f'href=\'../images/{media_name}\'', f'href="{data_uri}"')
    
    # Save SVG
    svg_path = preview_dir / f"slide_{idx:02d}.svg"
    with open(svg_path, 'w', encoding='utf-8') as f:
        f.write(svg_str)
        
    # Render to PDF page via fitz
    try:
        svg_doc = fitz.open("svg", svg_str.encode('utf-8'))
        pdf_bytes = svg_doc.convert_to_pdf()
        pdf_page = fitz.open("pdf", pdf_bytes)
        merged_pdf.insert_pdf(pdf_page)
        
        # Also render PNG preview from this page at 200 DPI (approx 2667x1500)
        pix = pdf_page[0].get_pixmap(dpi=200)
        png_path = preview_dir / f"slide_{idx:02d}.png"
        pix.save(str(png_path))
        print(f"Slide {idx:02d} exported to PNG ({pix.width}x{pix.height}) with embedded images.")
    except Exception as e:
        print(f"Error on slide {idx}: {e}")

merged_pdf.save(str(pdf_path))
merged_pdf.close()
print(f"Merged vector PDF saved successfully: {pdf_path}")

# Clean up temp_dir
import shutil
shutil.rmtree(temp_dir, ignore_errors=True)
print("Cleaned up temporary conversion files.")
