# -*- coding: utf-8 -*-
"""
Generator script for Bachelor Thesis Batch E:
Candidate Pool - Microstructure Mechanisms, High-Fe Window Exceptions, Strip vs Powder Phases.
Draft E1: 12 slides on Microstructure Evolution & Nucleation/Growth Mechanisms
Draft E2: 12 slides on High-Fe Wide Window Exceptions & Strip vs Powder Phase Contrast
"""

import os
import base64
from pathlib import Path

# Paths
WORKSPACE = Path(r"c:\Users\alone\OneDrive\Desktop\tools")
PROJECT_DIR = WORKSPACE / "projects" / "bachelor_E_ppt169_20261101"
OUTPUT_DIR = WORKSPACE / "output" / "20261101_bachelor-alloy-selection" / "drafts" / "E-mechanism-variants"
LOGO_PATH = WORKSPACE / "output" / "ppt-default-style" / "assets" / "buaa_logo.png"

# Read logo base64
with open(LOGO_PATH, "rb") as f:
    LOGO_B64 = base64.b64encode(f.read()).decode("ascii")

LOGO_SVG = f'<image href="data:image/png;base64,{LOGO_B64}" x="1030" y="30" width="190" height="42" preserveAspectRatio="xMidYMid meet"/>'

def get_header(tracker_text, title_text):
    return f"""  <!-- Header -->
  <text x="60" y="46" font-family="Microsoft YaHei" font-size="15" font-weight="bold" fill="#0352A4" letter-spacing="0.5">{tracker_text}</text>
  <text x="60" y="86" font-family="Microsoft YaHei" font-size="28" font-weight="bold" fill="#0F172A">{title_text}</text>
  <line x1="60" y1="104" x2="1220" y2="104" stroke="#CBD5E1" stroke-width="1.5"/>
  {LOGO_SVG}"""

def wrap_svg(content):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <rect width="1280" height="720" fill="#FFFFFF"/>
{content}
</svg>"""

print("Setup completed. Ready to build slides.")
