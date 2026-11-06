import os
import base64
import pymupdf

def main():
    base_dir = r"output/20261101_bachelor-alloy-selection/drafts/F-evidence-charts/revision_02"
    svg_dir = os.path.join(base_dir, "svg")
    preview_dir = os.path.join(base_dir, "previews")
    data_dir = os.path.join(base_dir, "data")
    sources_dir = os.path.join(base_dir, "sources")
    images_dir = os.path.join(base_dir, "images")

    os.makedirs(svg_dir, exist_ok=True)
    os.makedirs(preview_dir, exist_ok=True)
    os.makedirs(data_dir, exist_ok=True)
    os.makedirs(sources_dir, exist_ok=True)
    os.makedirs(images_dir, exist_ok=True)

    # 1. Base64 Assets
    logo_path = os.path.join(images_dir, "buaa_logo.png")
    with open(logo_path, "rb") as f:
        b64_logo = base64.b64encode(f.read()).decode("ascii")

    xrd_path = os.path.join(images_dir, "liu2024_fig5a_xrd.png")
    with open(xrd_path, "rb") as f:
        b64_xrd = base64.b64encode(f.read()).decode("ascii")

    # ==========================================
    # SLIDE 1: FeSiB Energy vs Particle Size
    # ==========================================
    svg1 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <!-- Background -->
  <rect width="1280" height="720" fill="#FFFFFF"/>
  <rect x="0" y="0" width="1280" height="6" fill="#0F4C81"/>

  <!-- BUAA Logo Top Right -->
  <image href="data:image/png;base64,{b64_logo}" x="1050" y="24" width="170" height="42" preserveAspectRatio="xMidYMid meet" />

  <!-- Header: Shortened title per repair-F-02 -->
  <text x="60" y="66" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="40" font-weight="bold" fill="#0F4C81">单脉冲能量与粒径的文献对照</text>
  <text x="60" y="104" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="22" fill="#64748B">FeSiB单脉冲放电能量与粉末粒径(D50/D99)实测变化 (Liu et al., 2024)</text>

  <!-- Main Chart Container (Left) -->
  <rect x="60" y="125" width="800" height="535" rx="8" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="85" y="165" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="24" font-weight="bold" fill="#1E293B">能量与粒径实测关联</text>

  <!-- Legend in single clean row with title -->
  <rect x="350" y="150" width="16" height="16" fill="#DC2626"/>
  <text x="374" y="165" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="22" font-weight="bold" fill="#DC2626">D99 (累计99%体积分数)</text>
  <circle cx="630" cy="158" r="8" fill="#0F4C81"/>
  <text x="646" y="165" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="22" font-weight="bold" fill="#0F4C81">D50 (中位粒径)</text>

  <!-- Plot Coordinates: Origin at (150, 565), X-end 820, Y-top 225 -->
  <!-- Y-Gridlines: 0, 5, 10, 15, 20 um -->
  <line x1="150" y1="565" x2="820" y2="565" stroke="#94A3B8" stroke-width="2"/>
  <line x1="150" y1="480" x2="820" y2="480" stroke="#E2E8F0" stroke-width="1.5" stroke-dasharray="4,4"/>
  <line x1="150" y1="395" x2="820" y2="395" stroke="#E2E8F0" stroke-width="1.5" stroke-dasharray="4,4"/>
  <line x1="150" y1="310" x2="820" y2="310" stroke="#E2E8F0" stroke-width="1.5" stroke-dasharray="4,4"/>
  <line x1="150" y1="225" x2="820" y2="225" stroke="#E2E8F0" stroke-width="1.5" stroke-dasharray="4,4"/>
  <line x1="150" y1="565" x2="150" y2="215" stroke="#94A3B8" stroke-width="2"/>

  <!-- Y-Ticks and Labels -->
  <text x="135" y="573" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="24" fill="#475569" text-anchor="end">0</text>
  <text x="135" y="488" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="24" fill="#475569" text-anchor="end">5</text>
  <text x="135" y="403" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="24" fill="#475569" text-anchor="end">10</text>
  <text x="135" y="318" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="24" fill="#475569" text-anchor="end">15</text>
  <text x="135" y="233" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="24" fill="#475569" text-anchor="end">20</text>
  <text x="160" y="200" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="22" font-weight="bold" fill="#1E293B" text-anchor="start">粒径 (μm)</text>

  <!-- X-Coordinates: E=1.08 -> x=220, E=1.56 -> x=405, E=1.98 -> x=575, E=2.52 -> x=755 -->
  <line x1="220" y1="565" x2="220" y2="575" stroke="#94A3B8" stroke-width="2"/>
  <line x1="405" y1="565" x2="405" y2="575" stroke="#94A3B8" stroke-width="2"/>
  <line x1="575" y1="565" x2="575" y2="575" stroke="#94A3B8" stroke-width="2"/>
  <line x1="755" y1="565" x2="755" y2="575" stroke="#94A3B8" stroke-width="2"/>

  <text x="220" y="605" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="24" font-weight="bold" fill="#1E293B" text-anchor="middle">1.08</text>
  <text x="405" y="605" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="24" font-weight="bold" fill="#1E293B" text-anchor="middle">1.56</text>
  <text x="575" y="605" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="24" font-weight="bold" fill="#1E293B" text-anchor="middle">1.98</text>
  <text x="755" y="605" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="24" font-weight="bold" fill="#1E293B" text-anchor="middle">2.52</text>
  <text x="487" y="642" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="26" font-weight="bold" fill="#1E293B" text-anchor="middle">单脉冲放电能量 E (mJ)</text>

  <!-- D99 Curve & Points:
       Scale: 17.0 px per um (20 um = 340 px from 565 to 225)
       1.08 mJ: 12.5 um -> y = 565 - 12.5 * 17.0 = 352.5
       1.56 mJ: 14.3 um -> y = 565 - 14.3 * 17.0 = 321.9
       1.98 mJ: 15.8 um -> y = 565 - 15.8 * 17.0 = 296.4
       2.52 mJ: 17.7 um -> y = 565 - 17.7 * 17.0 = 264.1
  -->
  <polyline points="220,352.5 405,321.9 575,296.4 755,264.1" fill="none" stroke="#DC2626" stroke-width="4"/>

  <!-- D99 Markers & Labels -->
  <rect x="211" y="343.5" width="18" height="18" fill="#DC2626"/>
  <text x="220" y="330" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="24" font-weight="bold" fill="#DC2626" text-anchor="middle">12.5 μm</text>

  <rect x="396" y="312.9" width="18" height="18" fill="#DC2626"/>
  <text x="405" y="300" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="24" font-weight="bold" fill="#DC2626" text-anchor="middle">14.3 μm</text>

  <rect x="566" y="287.4" width="18" height="18" fill="#DC2626"/>
  <text x="575" y="275" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="24" font-weight="bold" fill="#DC2626" text-anchor="middle">15.8 μm</text>

  <rect x="746" y="255.1" width="18" height="18" fill="#DC2626"/>
  <text x="755" y="242" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="24" font-weight="bold" fill="#DC2626" text-anchor="middle">17.7 μm</text>

  <!-- D50 Curve & Points:
       1.08 mJ: 3.9 um -> y = 565 - 3.9 * 17.0 = 498.7
       1.56 mJ: 4.5 um -> y = 565 - 4.5 * 17.0 = 488.5
       1.98 mJ: 5.0 um -> y = 565 - 5.0 * 17.0 = 480.0
       2.52 mJ: 5.9 um -> y = 565 - 5.9 * 17.0 = 464.7
  -->
  <polyline points="220,498.7 405,488.5 575,480.0 755,464.7" fill="none" stroke="#0F4C81" stroke-width="4"/>

  <!-- D50 Markers & Labels -->
  <circle cx="220" cy="498.7" r="9" fill="#0F4C81"/>
  <text x="220" y="535" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="24" font-weight="bold" fill="#0F4C81" text-anchor="middle">3.9 μm</text>

  <circle cx="405" cy="488.5" r="9" fill="#0F4C81"/>
  <text x="405" y="525" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="24" font-weight="bold" fill="#0F4C81" text-anchor="middle">4.5 μm</text>

  <circle cx="575" cy="480.0" r="9" fill="#0F4C81"/>
  <text x="575" y="516" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="24" font-weight="bold" fill="#0F4C81" text-anchor="middle">5.0 μm</text>

  <circle cx="755" cy="464.7" r="9" fill="#0F4C81"/>
  <text x="755" y="501" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="24" font-weight="bold" fill="#0F4C81" text-anchor="middle">5.9 μm</text>

  <!-- Right Explanation Card -->
  <rect x="880" y="125" width="340" height="535" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  <path d="M 880 133 A 8 8 0 0 1 888 125 L 1212 125 A 8 8 0 0 1 1220 133 L 1220 178 L 880 178 Z" fill="#0F4C81"/>
  <text x="905" y="161" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="26" font-weight="bold" fill="#FFFFFF">实测规律与定义说明</text>

  <!-- Card Body: font-size 28px, strictly concise (<120 chars) -->
  <text x="905" y="222" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="28" font-weight="bold" fill="#0F4C81">【粒径收敛特征】</text>
  <text x="905" y="265" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="28" fill="#334155">单脉冲能量由2.52 mJ</text>
  <text x="905" y="308" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="28" fill="#334155">降至1.08 mJ时，</text>
  <text x="905" y="351" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="28" fill="#334155">D50从5.9收敛至3.9 μm，</text>
  <text x="905" y="394" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="28" fill="#334155">D99从17.7降至12.5 μm。</text>

  <line x1="905" y1="422" x2="1195" y2="422" stroke="#CBD5E1" stroke-width="1.5"/>

  <text x="905" y="460" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="28" font-weight="bold" fill="#0F4C81">【D99物理定义】</text>
  <text x="905" y="503" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="28" fill="#334155">累计体积分数99%粒径，</text>
  <text x="905" y="546" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="28" fill="#334155">并非粉体绝对最大尺寸。</text>

  <line x1="905" y1="575" x2="1195" y2="575" stroke="#CBD5E1" stroke-width="1.5"/>

  <!-- Per repair-F-02: 改为“以上为该文4个工况的实测关联” -->
  <text x="905" y="618" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="22" fill="#64748B">注：以上为该文4个工况的实测关联。</text>

  <!-- Footnote -->
  <text x="60" y="695" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="20" fill="#64748B">来源：Liu et al., J. Mater. Process. Technol. 333 (2024) 118610, pp. 4–5, Table 1 &amp; Fig. 2.</text>
</svg>'''

    # ==========================================
    # SLIDE 2: SMC Core Loss Comparison
    # ==========================================
    # Shifted bars right (origin at 360), labels end at 345 (padding from left x=50: 15px)
    # Right card at x=830, width=400 (ends at 1230, right margin 50px)
    svg2 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <!-- Background -->
  <rect width="1280" height="720" fill="#FFFFFF"/>
  <rect x="0" y="0" width="1280" height="6" fill="#0F4C81"/>

  <!-- BUAA Logo Top Right -->
  <image href="data:image/png;base64,{b64_logo}" x="1050" y="24" width="170" height="42" preserveAspectRatio="xMidYMid meet" />

  <!-- Header: Clarified title per repair-F-02 -->
  <text x="60" y="66" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="40" font-weight="bold" fill="#0F4C81">同工艺软磁粉芯损耗对照 (100 kHz, 50 mT)</text>
  <text x="60" y="104" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="22" fill="#64748B">两种非晶粉芯(FeSiB, FeSiBCuNb)与晶态FeSi粉芯实测损耗对照 (Liu et al., 2024)</text>

  <!-- Main Chart Container (Left: width 760, from x=50 to 810) -->
  <rect x="50" y="125" width="760" height="535" rx="8" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="75" y="165" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="24" font-weight="bold" fill="#1E293B">软磁粉芯体积损耗 Pcv 测量值对比</text>

  <!-- Horizontal Bar Chart
       Origin X at 360, End at 682 (width 322 px for 140 mW/cm3 -> 2.3 px/(mW/cm3))
       Bar 1: FeSiB-SS -> 59.1 mW/cm3 * 2.3 = 135.9 px (ends at 495.9)
       Bar 2: FeSiBCuNb-SS -> 70.1 mW/cm3 * 2.3 = 161.2 px (ends at 521.2)
       Bar 3: 晶态 FeSi-SS -> 122.6 mW/cm3 * 2.3 = 282.0 px (ends at 642.0)
  -->

  <!-- Gridlines at 0, 20, 40, 60, 80, 100, 120, 140 -->
  <line x1="360" y1="190" x2="360" y2="480" stroke="#94A3B8" stroke-width="2"/>
  <line x1="406" y1="190" x2="406" y2="480" stroke="#F1F5F9" stroke-width="1.5"/>
  <line x1="452" y1="190" x2="452" y2="480" stroke="#F1F5F9" stroke-width="1.5"/>
  <line x1="498" y1="190" x2="498" y2="480" stroke="#F1F5F9" stroke-width="1.5"/>
  <line x1="544" y1="190" x2="544" y2="480" stroke="#F1F5F9" stroke-width="1.5"/>
  <line x1="590" y1="190" x2="590" y2="480" stroke="#F1F5F9" stroke-width="1.5"/>
  <line x1="636" y1="190" x2="636" y2="480" stroke="#F1F5F9" stroke-width="1.5"/>
  <line x1="682" y1="190" x2="682" y2="480" stroke="#F1F5F9" stroke-width="1.5"/>

  <!-- Bar 1: FeSiB-SS (Amorphous) -->
  <text x="345" y="240" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="26" font-weight="bold" fill="#0F4C81" text-anchor="end">FeSiB-SS (非晶微粉)</text>
  <rect x="360" y="205" width="135.9" height="52" rx="4" fill="#0F4C81"/>
  <text x="508" y="240" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="26" font-weight="bold" fill="#0F4C81">59.1 mW/cm³</text>

  <!-- Bar 2: FeSiBCuNb-SS (Amorphous precursor) -->
  <text x="345" y="335" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="26" font-weight="bold" fill="#2563EB" text-anchor="end">FeSiBCuNb-SS (前驱体)</text>
  <rect x="360" y="300" width="161.2" height="52" rx="4" fill="#2563EB"/>
  <text x="532" y="335" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="26" font-weight="bold" fill="#2563EB">70.1 mW/cm³</text>

  <!-- Bar 3: Crystalline FeSi-SS (Crystalline control) -->
  <text x="345" y="430" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="26" font-weight="bold" fill="#DC2626" text-anchor="end">FeSi-SS (晶态对照)</text>
  <rect x="360" y="395" width="282.0" height="52" rx="4" fill="#DC2626"/>
  <text x="654" y="430" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="26" font-weight="bold" fill="#DC2626">122.6 mW/cm³</text>

  <!-- Bottom Axis Line and Ticks -->
  <line x1="360" y1="480" x2="682" y2="480" stroke="#94A3B8" stroke-width="2"/>
  <line x1="360" y1="480" x2="360" y2="488" stroke="#94A3B8" stroke-width="2"/>
  <line x1="406" y1="480" x2="406" y2="488" stroke="#94A3B8" stroke-width="2"/>
  <line x1="452" y1="480" x2="452" y2="488" stroke="#94A3B8" stroke-width="2"/>
  <line x1="498" y1="480" x2="498" y2="488" stroke="#94A3B8" stroke-width="2"/>
  <line x1="544" y1="480" x2="544" y2="488" stroke="#94A3B8" stroke-width="2"/>
  <line x1="590" y1="480" x2="590" y2="488" stroke="#94A3B8" stroke-width="2"/>
  <line x1="636" y1="480" x2="636" y2="488" stroke="#94A3B8" stroke-width="2"/>
  <line x1="682" y1="480" x2="682" y2="488" stroke="#94A3B8" stroke-width="2"/>

  <text x="360" y="520" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="24" fill="#475569" text-anchor="middle">0</text>
  <text x="406" y="520" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="24" fill="#475569" text-anchor="middle">20</text>
  <text x="452" y="520" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="24" fill="#475569" text-anchor="middle">40</text>
  <text x="498" y="520" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="24" fill="#475569" text-anchor="middle">60</text>
  <text x="544" y="520" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="24" fill="#475569" text-anchor="middle">80</text>
  <text x="590" y="520" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="24" fill="#475569" text-anchor="middle">100</text>
  <text x="636" y="520" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="24" fill="#475569" text-anchor="middle">120</text>
  <text x="682" y="520" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="24" fill="#475569" text-anchor="middle">140</text>
  <text x="521" y="565" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="26" font-weight="bold" fill="#1E293B" text-anchor="middle">体积损耗 Pcv (mW/cm³)</text>

  <!-- Right Explanation Card (Shifted left to x=830, widened to 400px, ends safely at x=1230) -->
  <rect x="830" y="125" width="400" height="535" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  <path d="M 830 133 A 8 8 0 0 1 838 125 L 1222 125 A 8 8 0 0 1 1230 133 L 1230 178 L 830 178 Z" fill="#0F4C81"/>
  <text x="855" y="161" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="26" font-weight="bold" fill="#FFFFFF">工艺条件与数据边界</text>

  <!-- Card Body: font-size >= 28px, strictly as specified in repair-F-02 -->
  <text x="855" y="230" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="28" font-weight="bold" fill="#0F4C81">【统一制备工艺】</text>
  <text x="855" y="278" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="28" fill="#334155">1wt%酚醛，800MPa；</text>
  <text x="855" y="326" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="28" fill="#334155">N₂下423K×1h、673K×1h。</text>

  <line x1="855" y1="375" x2="1205" y2="375" stroke="#CBD5E1" stroke-width="1.5"/>

  <text x="855" y="425" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="28" font-weight="bold" fill="#0F4C81">【对比边界说明】</text>
  <text x="855" y="473" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="28" fill="#334155">粒径、密度不同，</text>
  <text x="855" y="521" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="28" fill="#334155">不能归因于成分单一因素。</text>

  <line x1="855" y1="565" x2="1205" y2="565" stroke="#CBD5E1" stroke-width="1.5"/>

  <text x="855" y="610" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="22" fill="#64748B">注：两种非晶粉芯与晶态FeSi对照。</text>

  <!-- Footnote: Clean citation without production meta-comments per repair-F-02 -->
  <text x="60" y="695" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="20" fill="#64748B">来源：Liu et al., J. Mater. Process. Technol. 333 (2024) 118610, p. 8, Fig. 5(f).</text>
</svg>'''

    # ==========================================
    # SLIDE 3: Raw XRD Pattern & Phase Evidence
    # ==========================================
    # Per repair-F-02:
    # 1. Title changed to: 原文XRD：粉末的非晶特征
    # 2. Do NOT write "确证主体/100%"
    # 3. Delete entire Ms statement
    # 4. Enlarge authentic Fig 5a
    # 5. Right side strictly:
    #    "FeSiB与FeSiBCuNb粉末显示非晶弥散特征。不能由含Cu/Nb直接称为纳米晶FINEMET；XRD不能据此给出全样100%非晶。"
    svg3 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <!-- Background -->
  <rect width="1280" height="720" fill="#FFFFFF"/>
  <rect x="0" y="0" width="1280" height="6" fill="#0F4C81"/>

  <!-- BUAA Logo Top Right -->
  <image href="data:image/png;base64,{b64_logo}" x="1050" y="24" width="170" height="42" preserveAspectRatio="xMidYMid meet" />

  <!-- Header: Title updated per repair-F-02 -->
  <text x="60" y="66" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="40" font-weight="bold" fill="#0F4C81">原文XRD：粉末的非晶特征</text>
  <text x="60" y="104" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="22" fill="#64748B">放电粉末与母合金条带XRD谱线对比 (Liu et al., 2024 Fig. 5a)</text>

  <!-- Left Card: Fig 5(a) Subfigure Box (Enlarged to width 670, height 535) -->
  <rect x="50" y="125" width="670" height="535" rx="8" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="75" y="158" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="22" font-weight="bold" fill="#0F4C81">原文 Fig. 5(a) 原始实验谱线 (条带与粉末对比)</text>

  <!-- Embedded Authentic Fig 5(a) Image (Enlarged: width 630, height 485) -->
  <image href="data:image/png;base64,{b64_xrd}" x="70" y="166" width="630" height="485" preserveAspectRatio="xMidYMid meet"/>

  <!-- Right Card: Material Analysis and Constraints (width 490, x=740 to 1230) -->
  <rect x="740" y="125" width="490" height="535" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  <path d="M 740 133 A 8 8 0 0 1 748 125 L 1222 125 A 8 8 0 0 1 1230 133 L 1230 178 L 740 178 Z" fill="#0F4C81"/>
  <text x="765" y="161" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="26" font-weight="bold" fill="#FFFFFF">谱线特征解读与状态边界限定</text>

  <!-- Right Card Body: font-size >= 28px, strictly as specified in repair-F-02 -->
  <text x="765" y="235" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="28" font-weight="bold" fill="#0F4C81">【非晶弥散特征】</text>
  <text x="765" y="285" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="28" fill="#334155">FeSiB与FeSiBCuNb粉末</text>
  <text x="765" y="335" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="28" fill="#334155">显示非晶弥散特征。</text>

  <line x1="765" y1="385" x2="1205" y2="385" stroke="#CBD5E1" stroke-width="1.5"/>

  <text x="765" y="435" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="28" font-weight="bold" fill="#0F4C81">【状态与命名限定】</text>
  <text x="765" y="485" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="28" fill="#334155">不能由含Cu/Nb直接称为</text>
  <text x="765" y="535" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="28" fill="#334155">纳米晶FINEMET；</text>
  <text x="765" y="585" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="28" fill="#334155">XRD不能据此给出全样100%非晶。</text>

  <line x1="765" y1="615" x2="1205" y2="615" stroke="#CBD5E1" stroke-width="1.5"/>

  <!-- Two-line note to eliminate any clipping -->
  <text x="765" y="635" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="18" fill="#64748B">注：保留原始谱线坐标与图例，</text>
  <text x="765" y="655" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="18" fill="#64748B">对照组晶态FeSi呈现尖锐bcc衍射峰。</text>

  <!-- Footnote -->
  <text x="60" y="695" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="20" fill="#64748B">来源：Liu et al., J. Mater. Process. Technol. 333 (2024) 118610, pp. 8–9, Fig. 5(a) 及正文.</text>
</svg>'''

    # Write SVGs
    f1_svg = os.path.join(svg_dir, "01_energy_vs_particle_size.svg")
    f2_svg = os.path.join(svg_dir, "02_smc_core_loss_comparison.svg")
    f3_svg = os.path.join(svg_dir, "03_raw_xrd_phase_evidence.svg")

    with open(f1_svg, "w", encoding="utf-8") as f:
        f.write(svg1)
    with open(f2_svg, "w", encoding="utf-8") as f:
        f.write(svg2)
    with open(f3_svg, "w", encoding="utf-8") as f:
        f.write(svg3)

    print("Successfully generated 3 SVG files for revision_02.")

    # Render PNG previews and multi-page PDF using PyMuPDF
    pdf_path = os.path.join(base_dir, "F_evidence_charts_revision_02.pdf")
    pdf_doc = pymupdf.open()

    svgs = [
        ("01_energy_vs_particle_size.png", svg1),
        ("02_smc_core_loss_comparison.png", svg2),
        ("03_raw_xrd_phase_evidence.png", svg3)
    ]

    for png_name, svg_content in svgs:
        doc = pymupdf.open("svg", svg_content.encode("utf-8"))
        page = doc[0]
        # 150 DPI gives 2667x1500 sharp preview
        pix = page.get_pixmap(dpi=150)
        png_path = os.path.join(preview_dir, png_name)
        pix.save(png_path)
        print(f"Rendered preview: {png_path} ({pix.width}x{pix.height})")

        pdf_bytes = doc.convert_to_pdf()
        temp_pdf = pymupdf.open("pdf", pdf_bytes)
        pdf_doc.insert_pdf(temp_pdf)

    pdf_doc.save(pdf_path)
    print(f"Successfully saved combined PDF: {pdf_path}")

    # Generate Data CSV
    csv_path = os.path.join(data_dir, "revision_02_charts_data.csv")
    with open(csv_path, "w", encoding="utf-8") as f:
        f.write("""Slide_ID,Chart_Name,Material,Parameter,Value,Unit,Test_Condition,Reference_Source
Slide_01,Energy_vs_Particle_Size,FeSiB,Discharge_Energy_E,1.08,mJ,Single-pulse discharge spark erosion,Liu2024 JMPT Table 1 / Fig 2
Slide_01,Energy_vs_Particle_Size,FeSiB,D50,3.9,um,Single-pulse discharge spark erosion,Liu2024 JMPT Table 1 / Fig 2
Slide_01,Energy_vs_Particle_Size,FeSiB,D99,12.5,um,Single-pulse discharge spark erosion,Liu2024 JMPT Table 1 / Fig 2
Slide_01,Energy_vs_Particle_Size,FeSiB,Discharge_Energy_E,1.56,mJ,Single-pulse discharge spark erosion,Liu2024 JMPT Table 1 / Fig 2
Slide_01,Energy_vs_Particle_Size,FeSiB,D50,4.5,um,Single-pulse discharge spark erosion,Liu2024 JMPT Table 1 / Fig 2
Slide_01,Energy_vs_Particle_Size,FeSiB,D99,14.3,um,Single-pulse discharge spark erosion,Liu2024 JMPT Table 1 / Fig 2
Slide_01,Energy_vs_Particle_Size,FeSiB,Discharge_Energy_E,1.98,mJ,Single-pulse discharge spark erosion,Liu2024 JMPT Table 1 / Fig 2
Slide_01,Energy_vs_Particle_Size,FeSiB,D50,5.0,um,Single-pulse discharge spark erosion,Liu2024 JMPT Table 1 / Fig 2
Slide_01,Energy_vs_Particle_Size,FeSiB,D99,15.8,um,Single-pulse discharge spark erosion,Liu2024 JMPT Table 1 / Fig 2
Slide_01,Energy_vs_Particle_Size,FeSiB,Discharge_Energy_E,2.52,mJ,Single-pulse discharge spark erosion,Liu2024 JMPT Table 1 / Fig 2
Slide_01,Energy_vs_Particle_Size,FeSiB,D50,5.9,um,Single-pulse discharge spark erosion,Liu2024 JMPT Table 1 / Fig 2
Slide_01,Energy_vs_Particle_Size,FeSiB,D99,17.7,um,Single-pulse discharge spark erosion,Liu2024 JMPT Table 1 / Fig 2
Slide_02,SMC_Core_Loss,FeSiB-SS,Core_Loss_Pcv,59.1,mW/cm3,100 kHz 50 mT; 1wt% phenolic resin; 800MPa; 423K/1h+673K/1h,Liu2024 JMPT p8 Fig 5f
Slide_02,SMC_Core_Loss,FeSiBCuNb-SS,Core_Loss_Pcv,70.1,mW/cm3,100 kHz 50 mT; 1wt% phenolic resin; 800MPa; 423K/1h+673K/1h,Liu2024 JMPT p8 Fig 5f
Slide_02,SMC_Core_Loss,FeSi-SS,Core_Loss_Pcv,122.6,mW/cm3,100 kHz 50 mT; 1wt% phenolic resin; 800MPa; 423K/1h+673K/1h,Liu2024 JMPT p8 Fig 5f
Slide_03,Raw_XRD_Evidence,FeSiB,Phase_State,Amorphous_diffuse_halo,-,2.52 mJ discharge spark erosion,Liu2024 JMPT p9 Fig 5a
Slide_03,Raw_XRD_Evidence,FeSiBCuNb,Phase_State,Amorphous_diffuse_halo,-,2.52 mJ discharge spark erosion,Liu2024 JMPT p9 Fig 5a
Slide_03,Raw_XRD_Evidence,FeSi,Phase_State,Crystalline_bcc_peaks,-,2.52 mJ discharge spark erosion,Liu2024 JMPT p9 Fig 5a
""")
    print(f"Saved verified data CSV: {csv_path}")

    # Generate Markdown Provenance
    sources_doc = os.path.join(sources_dir, "revision_02_sources.md")
    with open(sources_doc, "w", encoding="utf-8") as f:
        f.write("""# Batch F Revision 02: 证据大图第2轮收尾报告

## 一、修订背景与执行边界
根据 `output/20261101_bachelor-alloy-selection/review/round-1200/repair-F-02.md` 指令：
1. **原稿保留**：完整保留原 24 页初稿与 `revision_01` 修订稿，在 `revision_02` 独立交付。
2. **三页精准修正**：
   - **Slide 1**：删除“调低能量可有效收缩熔滴”独立机制推断，调整为“以上为该文4个工况的实测关联”；标题缩为“单脉冲能量与粒径的文献对照”，避免长标题逼近右上角北航校徽。
   - **Slide 2**：修复右侧卡片与底部脚注的边界裁切问题。将右侧卡片左移并加宽（x=830, width=400），严格保留指定正文：“1wt%酚醛，800MPa；N₂下423K×1h、673K×1h。粒径、密度不同，不能归因于成分单一因素。”（不用摄氏换算）。标题与副标题明确为“两种非晶粉芯与晶态FeSi对照”，防止误把全部三组合称非晶。来源脚注彻底删除制作过程评注。
   - **Slide 3**：保留真实 Fig. 5(a) 原始实验谱线并进一步放大。标题更新为“原文XRD：粉末的非晶特征”，不写“确证主体/100%”。彻底删除非必要的定量 Ms 表述。右侧文字严格控制为：“FeSiB与FeSiBCuNb粉末显示非晶弥散特征。不能由含Cu/Nb直接称为纳米晶FINEMET；XRD不能据此给出全样100%非晶。”
3. **交付标准**：仅交付源 SVG、高分辨率预览 PNG、矢量合订 PDF、数据表及溯源说明，不手写 OOXML 简化导出器，PPTX 由 Codex 环境统一编译导出。

---

## 二、页面数据核实与来源定位

### 1. Slide 1: 单脉冲能量与粒径的文献对照
- **文献出处**：Liu et al., JMPT 333 (2024) 118610, pp. 4–5, Table 1 & Fig. 2.
- **实测数据保持**：
  - $E = 1.08\\text{ mJ}$: $D_{50} = 3.9\\,\\mu\\text{m}$, $D_{99} = 12.5\\,\\mu\\text{m}$
  - $E = 1.56\\text{ mJ}$: $D_{50} = 4.5\\,\\mu\\text{m}$, $D_{99} = 14.3\\,\\mu\\text{m}$
  - $E = 1.98\\text{ mJ}$: $D_{50} = 5.0\\,\\mu\\text{m}$, $D_{99} = 15.8\\,\\mu\\text{m}$
  - $E = 2.52\\text{ mJ}$: $D_{50} = 5.9\\,\\mu\\text{m}$, $D_{99} = 17.7\\,\\mu\\text{m}$
- **科学说明**：$D_{99}$ 为累计体积分数 99% 的名义粒径，非绝对最大颗粒尺寸；文中标注为该文 4 个工况的实测关联。

### 2. Slide 2: 同工艺软磁粉芯损耗对照 (100 kHz, 50 mT)
- **文献出处**：Liu et al., JMPT 333 (2024) 118610, p. 8, Fig. 5(f).
- **制备与成型工艺参数**：
  - 1 wt.% 酚醛树脂包覆，800 MPa 冷压成型；
  - 高纯 $\\text{N}_2$ 保护下 $423\\text{ K} \\times 1\\text{ h}$ 与 $673\\text{ K} \\times 1\\text{ h}$ 两段退火（保持原文绝对温度 K 标定）。
- **核准体积损耗数据 ($100\\text{ kHz}, 50\\text{ mT}$)**：
  - **FeSiB-SS (微细非晶粉芯)**：$59.1\\text{ mW/cm}^3$
  - **FeSiBCuNb-SS (非晶前驱体粉芯)**：$70.1\\text{ mW/cm}^3$
  - **晶态 FeSi-SS (工业晶态对照组)**：$122.6\\text{ mW/cm}^3$
- **科学说明**：各粉体粒径、生坯密度不同，不能归因于成分单一因素；亦不否定优化退火析出纳米晶的 FINEMET 合金性能。

### 3. Slide 3: 原文XRD：粉末的非晶特征
- **文献出处**：Liu et al., JMPT 333 (2024) 118610, pp. 8–9, Fig. 5(a) 及正文.
- **谱线特征**：
  - FeSiB 与 FeSiBCuNb 粉末均呈现典型非晶弥散馒头峰；
  - 对照组 FeSi 晶态合金呈现尖锐 bcc 衍射峰；
  - 明确指出不能由含 Cu/Nb 直接称为纳米晶 FINEMET；XRD 衍射技术本身不能据此断言全样 100% 非晶。

---

## 三、文件清单
- `svg/01_energy_vs_particle_size.svg`
- `svg/02_smc_core_loss_comparison.svg`
- `svg/03_raw_xrd_phase_evidence.svg`
- `previews/01_energy_vs_particle_size.png`
- `previews/02_smc_core_loss_comparison.png`
- `previews/03_raw_xrd_phase_evidence.png`
- `F_evidence_charts_revision_02.pdf`
- `data/revision_02_charts_data.csv`
- `images/liu2024_fig5a_xrd.png`
- `images/buaa_logo.png`
""")
    print(f"Saved provenance report: {sources_doc}")

    # Generate README.md
    readme_path = os.path.join(base_dir, "README.md")
    with open(readme_path, "w", encoding="utf-8") as f:
        f.write("""# 批次 F 第2轮收尾修订稿 (Revision 02)

本目录为严格按照 `output/20261101_bachelor-alloy-selection/review/round-1200/repair-F-02.md` 执行的 3 张证据大图终版修订产物。

## 修订要点落实
1. **Slide 1**：标题缩短为“单脉冲能量与粒径的文献对照”；删除机制外推，更新为“以上为该文4个工况的实测关联”。
2. **Slide 2**：修复右侧卡片与底部脚注边界；卡片左移并加宽；文字精炼为“1wt%酚醛，800MPa；N₂下423K×1h、673K×1h。粒径、密度不同，不能归因于成分单一因素。”（无摄氏换算）；标明两种非晶粉芯与晶态FeSi对照；脚注清除制作过程评述。
3. **Slide 3**：标题更新为“原文XRD：粉末的非晶特征”；删除整段 Ms 描述；真实 Fig 5(a) 显著放大；右侧明确非晶弥散特征、纳米晶 FINEMET 命名限定及 100% 非晶不可外推原则。
""")
    print(f"Saved README: {readme_path}")

if __name__ == "__main__":
    main()
