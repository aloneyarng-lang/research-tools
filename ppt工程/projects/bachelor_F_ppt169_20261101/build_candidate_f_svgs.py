# -*- coding: utf-8 -*-
"""
Build Candidate Batch F SVG Slides (24 Slides total: Draft F1 [12 slides] + Draft F2 [12 slides])
Strictly adhering to PPT Master 'reference-research-blue' style rules:
- Canvas: 1280 x 720
- Microsoft YaHei & Arial
- Titles: 28-32 pt bold
- Body text & Table text: >= 20 pt (font-size="20" to "24")
- Key labels: >= 18 pt (font-size="18" to "20")
- Top-Right BUAA Logo on EVERY slide
- Rigorous provenanced facts from projects/20261101_alloy_research.md & .facts.json
- Strictly NO fabricated data or duplicate evidence accounting
"""

import os
import shutil

WIDTH = 1280
HEIGHT = 720

def get_base_svg(title, category_tag, slide_no, total_slides):
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" width="{WIDTH}" height="{HEIGHT}">
  <defs>
    <style>
      .title {{ font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 30px; font-weight: bold; fill: #0F4C81; }}
      .tag {{ font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; font-weight: bold; fill: #0284C7; letter-spacing: 0.5px; }}
      .body-bold {{ font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 21px; font-weight: bold; fill: #0F172A; }}
      .body {{ font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: normal; fill: #1E293B; }}
      .body-muted {{ font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: normal; fill: #475569; }}
      .label {{ font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 18px; font-weight: bold; fill: #0369A1; }}
      .label-alert {{ font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 18px; font-weight: bold; fill: #DC2626; }}
      .label-muted {{ font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 18px; font-weight: normal; fill: #64748B; }}
      .footnote {{ font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; fill: #64748B; }}
      .table-hdr {{ font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: bold; fill: #FFFFFF; }}
      .table-cell {{ font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; fill: #1E293B; }}
      .table-cell-bold {{ font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: bold; fill: #0F4C81; }}
    </style>
    <linearGradient id="headerGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#0F4C81" />
      <stop offset="100%" stop-color="#0284C7" />
    </linearGradient>
    <linearGradient id="cardGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" />
      <stop offset="100%" stop-color="#F8FAFC" />
    </linearGradient>
    <filter id="cardShadow" x="-2%" y="-2%" width="104%" height="106%" filterUnits="userSpaceOnUse">
      <feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="#0F172A" flood-opacity="0.06"/>
    </filter>
  </defs>

  <!-- Clean Canvas Background -->
  <rect width="{WIDTH}" height="{HEIGHT}" fill="#FFFFFF" />

  <!-- Top Decorative Accent Line -->
  <rect x="0" y="0" width="{WIDTH}" height="5" fill="url(#headerGrad)" />

  <!-- Slide Header -->
  <text x="60" y="44" class="tag">{category_tag}</text>
  <text x="60" y="78" class="title">{title}</text>

  <!-- Top-Right BUAA Logo -->
  <image href="../images/buaa_logo.png" x="1050" y="24" width="170" height="42" preserveAspectRatio="xMidYMid meet" />

  <!-- Slide Footer / Page Index -->
  <line x1="60" y1="675" x2="1220" y2="675" stroke="#E2E8F0" stroke-width="1" />
  <text x="60" y="698" class="footnote">北京航空航天大学 ｜ 本科毕设材料选型独立候选池批次F ｜ 证据核验基准 [F001–F015]</text>
  <text x="1170" y="698" class="footnote" text-anchor="end">Slide {slide_no} / {total_slides}</text>
'''
    return svg

def finish_svg(svg_content):
    return svg_content + "\n</svg>"

print("Helper defined.")
