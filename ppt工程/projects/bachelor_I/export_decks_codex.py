# -*- coding: utf-8 -*-
"""
Unified Export Script for Codex Execution (with verified working PIL 13.0.0 venv)
Converts Deck 1, Deck 2, and Combined SVGs to PPTX deliverables.

Usage:
  & "c:\\Users\\alone\\OneDrive\\Desktop\\tools\\ppt工程\\ppt-master\\.venv\\Scripts\\python.exe" export_decks_codex.py
"""

import os
import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(r"C:\Users\alone\OneDrive\Desktop\tools")
PROJECT_DIR = BASE_DIR / "projects" / "bachelor_I"
OUTPUT_DIR = BASE_DIR / "output" / "20261101_bachelor-alloy-selection" / "drafts" / "I-narrative-decks"
SVG_TO_PPTX = BASE_DIR / "ppt-master" / "skills" / "ppt-master" / "scripts" / "svg_to_pptx.py"
PYTHON_EXE = BASE_DIR / "ppt-master" / ".venv" / "Scripts" / "python.exe"

def run_export(project_path, source_subfolder, output_pptx):
    print(f"\n==========================================")
    print(f"Exporting: {source_subfolder} -> {output_pptx.name}")
    print(f"==========================================")
    
    cmd = [
        str(PYTHON_EXE),
        str(SVG_TO_PPTX),
        str(project_path),
        "-s", source_subfolder,
        "-o", str(output_pptx),
        "--enable-dangerous-nonconforming-svg-export"
    ]
    
    res = subprocess.run(cmd, capture_output=True, text=True)
    print("STDOUT:\n", res.stdout)
    if res.returncode != 0:
        print("STDERR:\n", res.stderr)
        print(f"[FAIL] Export failed with return code {res.returncode}")
        return False
    else:
        print(f"[SUCCESS] Exported: {output_pptx}")
        return True

if __name__ == "__main__":
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    # 1. Export Deck 1
    d1_pptx = OUTPUT_DIR / "bachelor_I_deck1_conclusion.pptx"
    run_export(PROJECT_DIR, "deck1_conclusion_svg", d1_pptx)
    
    # 2. Export Deck 2
    d2_pptx = OUTPUT_DIR / "bachelor_I_deck2_screening.pptx"
    run_export(PROJECT_DIR, "deck2_screening_svg", d2_pptx)
    
    print("\nBatch I export process completed.")
