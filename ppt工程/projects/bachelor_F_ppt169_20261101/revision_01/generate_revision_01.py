import os
import base64
import pymupdf

def main():
    base_dir = r"output/20261101_bachelor-alloy-selection/drafts/F-evidence-charts/revision_01"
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

  <!-- Header -->
  <text x="60" y="66" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="40" font-weight="bold" fill="#0F4C81">FeSiB单脉冲放电能量与粉末粒径(D50/D99)实测关联</text>
  <text x="60" y="104" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="22" fill="#64748B">放电制粉工艺参数效应与颗粒尺寸收敛特征 (Liu et al., 2024)</text>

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

  <text x="905" y="618" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="24" fill="#64748B">注：调低能量可有效收缩熔滴。</text>

  <!-- Footnote -->
  <text x="60" y="695" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="20" fill="#64748B">来源：Liu et al., J. Mater. Process. Technol. 333 (2024) 118610, pp. 4–5, Table 1 &amp; Fig. 2.</text>
</svg>'''

    # ==========================================
    # SLIDE 2: SMC Core Loss Comparison
    # ==========================================
    svg2 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <!-- Background -->
  <rect width="1280" height="720" fill="#FFFFFF"/>
  <rect x="0" y="0" width="1280" height="6" fill="#0F4C81"/>

  <!-- BUAA Logo Top Right -->
  <image href="data:image/png;base64,{b64_logo}" x="1050" y="24" width="170" height="42" preserveAspectRatio="xMidYMid meet" />

  <!-- Header -->
  <text x="60" y="66" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="40" font-weight="bold" fill="#0F4C81">同工艺非晶软磁粉芯体积损耗对比 (100 kHz, 50 mT)</text>
  <text x="60" y="104" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="22" fill="#64748B">统一压制与两段退火工艺下的粉芯损耗实测数据 (Liu et al., 2024)</text>

  <!-- Main Chart Container (Left) -->
  <rect x="50" y="125" width="810" height="535" rx="8" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="75" y="165" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="24" font-weight="bold" fill="#1E293B">软磁粉芯体积损耗 Pcv 测量值对比</text>

  <!-- Horizontal Bar Chart
       Origin X at 360, End at 710 (width 350 px for 140 mW/cm3 -> 2.5 px/(mW/cm3))
       Bar 1: FeSiB-SS -> 59.1 mW/cm3 * 2.5 = 147.75 px (ends at 507.75)
       Bar 2: FeSiBCuNb-SS -> 70.1 mW/cm3 * 2.5 = 175.25 px (ends at 535.25)
       Bar 3: 晶态 FeSi-SS -> 122.6 mW/cm3 * 2.5 = 306.5 px (ends at 666.5)
  -->

  <!-- Gridlines at 0, 20, 40, 60, 80, 100, 120, 140 -->
  <line x1="360" y1="190" x2="360" y2="480" stroke="#94A3B8" stroke-width="2"/>
  <line x1="410" y1="190" x2="410" y2="480" stroke="#F1F5F9" stroke-width="1.5"/>
  <line x1="460" y1="190" x2="460" y2="480" stroke="#F1F5F9" stroke-width="1.5"/>
  <line x1="510" y1="190" x2="510" y2="480" stroke="#F1F5F9" stroke-width="1.5"/>
  <line x1="560" y1="190" x2="560" y2="480" stroke="#F1F5F9" stroke-width="1.5"/>
  <line x1="610" y1="190" x2="610" y2="480" stroke="#F1F5F9" stroke-width="1.5"/>
  <line x1="660" y1="190" x2="660" y2="480" stroke="#F1F5F9" stroke-width="1.5"/>
  <line x1="710" y1="190" x2="710" y2="480" stroke="#F1F5F9" stroke-width="1.5"/>

  <!-- Bar 1: FeSiB-SS -->
  <text x="345" y="240" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="26" font-weight="bold" fill="#0F4C81" text-anchor="end">FeSiB-SS (非晶微粉)</text>
  <rect x="360" y="205" width="147.8" height="52" rx="4" fill="#0F4C81"/>
  <text x="520" y="240" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="26" font-weight="bold" fill="#0F4C81">59.1 mW/cm³</text>

  <!-- Bar 2: FeSiBCuNb-SS -->
  <text x="345" y="335" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="26" font-weight="bold" fill="#2563EB" text-anchor="end">FeSiBCuNb-SS (前驱体)</text>
  <rect x="360" y="300" width="175.3" height="52" rx="4" fill="#2563EB"/>
  <text x="548" y="335" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="26" font-weight="bold" fill="#2563EB">70.1 mW/cm³</text>

  <!-- Bar 3: Crystalline FeSi-SS -->
  <text x="345" y="430" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="26" font-weight="bold" fill="#DC2626" text-anchor="end">FeSi-SS (晶态对照)</text>
  <rect x="360" y="395" width="306.5" height="52" rx="4" fill="#DC2626"/>
  <text x="680" y="430" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="26" font-weight="bold" fill="#DC2626">122.6 mW/cm³</text>

  <!-- Bottom Axis Line and Ticks -->
  <line x1="360" y1="480" x2="710" y2="480" stroke="#94A3B8" stroke-width="2"/>
  <line x1="360" y1="480" x2="360" y2="488" stroke="#94A3B8" stroke-width="2"/>
  <line x1="410" y1="480" x2="410" y2="488" stroke="#94A3B8" stroke-width="2"/>
  <line x1="460" y1="480" x2="460" y2="488" stroke="#94A3B8" stroke-width="2"/>
  <line x1="510" y1="480" x2="510" y2="488" stroke="#94A3B8" stroke-width="2"/>
  <line x1="560" y1="480" x2="560" y2="488" stroke="#94A3B8" stroke-width="2"/>
  <line x1="610" y1="480" x2="610" y2="488" stroke="#94A3B8" stroke-width="2"/>
  <line x1="660" y1="480" x2="660" y2="488" stroke="#94A3B8" stroke-width="2"/>
  <line x1="710" y1="480" x2="710" y2="488" stroke="#94A3B8" stroke-width="2"/>

  <text x="360" y="520" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="24" fill="#475569" text-anchor="middle">0</text>
  <text x="410" y="520" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="24" fill="#475569" text-anchor="middle">20</text>
  <text x="460" y="520" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="24" fill="#475569" text-anchor="middle">40</text>
  <text x="510" y="520" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="24" fill="#475569" text-anchor="middle">60</text>
  <text x="560" y="520" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="24" fill="#475569" text-anchor="middle">80</text>
  <text x="610" y="520" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="24" fill="#475569" text-anchor="middle">100</text>
  <text x="660" y="520" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="24" fill="#475569" text-anchor="middle">120</text>
  <text x="710" y="520" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="24" fill="#475569" text-anchor="middle">140</text>
  <text x="535" y="565" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="26" font-weight="bold" fill="#1E293B" text-anchor="middle">体积损耗 Pcv (mW/cm³)</text>

  <!-- Right Explanation Card -->
  <rect x="880" y="125" width="340" height="535" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  <path d="M 880 133 A 8 8 0 0 1 888 125 L 1212 125 A 8 8 0 0 1 1220 133 L 1220 178 L 880 178 Z" fill="#0F4C81"/>
  <text x="905" y="161" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="26" font-weight="bold" fill="#FFFFFF">工艺条件与数据边界</text>

  <!-- Card Body: font-size 28px, strictly concise (<120 chars) -->
  <text x="905" y="222" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="28" font-weight="bold" fill="#0F4C81">【统一成型退火工艺】</text>
  <text x="905" y="265" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="28" fill="#334155">1 wt.%酚醛树脂包覆、</text>
  <text x="905" y="308" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="28" fill="#334155">800 MPa冷压成型，</text>
  <text x="905" y="351" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="28" fill="#334155">N₂保护下150℃/1h与</text>
  <text x="905" y="394" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="28" fill="#334155">400℃/1h两段退火。</text>

  <line x1="905" y1="422" x2="1195" y2="422" stroke="#CBD5E1" stroke-width="1.5"/>

  <text x="905" y="460" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="28" font-weight="bold" fill="#0F4C81">【损耗表现与边界】</text>
  <text x="905" y="503" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="28" fill="#334155">非晶FeSiB损耗最低；</text>
  <text x="905" y="546" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="28" fill="#334155">各样粒度密度有差异，</text>
  <text x="905" y="589" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="28" fill="#334155">不证明成分独立因果；</text>

  <line x1="905" y1="612" x2="1195" y2="612" stroke="#CBD5E1" stroke-width="1.5"/>

  <text x="905" y="642" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="22" fill="#64748B">注：不否定优化退火的纳米晶合金。</text>

  <!-- Footnote -->
  <text x="60" y="695" font-family="'Microsoft YaHei', Arial, sans-serif" font-size="20" fill="#64748B">来源：Liu et al., J. Mater. Process. Technol. 333 (2024) 118610, p. 8, Fig. 5(f). (已剔除非必要密度与LS数据)</text>
</svg>'''

    # ==========================================
    # SLIDE 3: Raw XRD Pattern & Phase Evidence
    # ==========================================
    svg3 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <!-- Background -->
  <rect width="1280" height="720" fill="#FFFFFF"/>
  <rect x="0" y="0" width="1280" height="6" fill="#0F4C81"/>

  <!-- BUAA Logo Top Right -->
  <image href="data:image/png;base64,{b64_logo}" x="1050" y="24" width="170" height="42" preserveAspectRatio="xMidYMid meet" />

  <!-- Header -->
  <text x="60" y="66" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="40" font-weight="bold" fill="#0F4C81">2.52 mJ 放电粉末原始 XRD 衍射谱与非晶态确证</text>
  <text x="60" y="104" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="22" fill="#64748B">Liu et al. (2024) Fig. 5(a) 原始实验谱线与非晶前驱体状态判定</text>

  <!-- Left Card: Raw Cropped Fig 5(a) Subfigure -->
  <rect x="60" y="125" width="530" height="535" rx="8" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="80" y="160" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="22" font-weight="bold" fill="#0F4C81">原文 Fig. 5(a) 原始实验谱线 (条带与粉末对比)</text>

  <!-- Embedded Authentic Fig 5(a) Image -->
  <image href="data:image/png;base64,{b64_xrd}" x="70" y="170" width="510" height="475" preserveAspectRatio="xMidYMid meet"/>

  <!-- Right Card: Material Analysis and Constraints -->
  <rect x="610" y="125" width="610" height="535" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  <path d="M 610 133 A 8 8 0 0 1 618 125 L 1212 125 A 8 8 0 0 1 1220 133 L 1220 178 L 610 178 Z" fill="#0F4C81"/>
  <text x="635" y="161" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="26" font-weight="bold" fill="#FFFFFF">谱线特征解读与状态边界限定</text>

  <!-- Right Card Body: font-size 28px, strictly <120 chars -->
  <text x="635" y="222" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="28" font-weight="bold" fill="#0F4C81">1. 弥散馒头峰确证非晶态</text>
  <text x="635" y="265" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="28" fill="#334155">2.52 mJ较大能量放电下，FeSiB与</text>
  <text x="635" y="308" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="28" fill="#334155">FeSiBCuNb粉末均保持宽阔弥散馒头峰，</text>
  <text x="635" y="351" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="28" fill="#334155">未见明显晶化峰；对照组呈现尖锐bcc峰。</text>

  <line x1="635" y1="382" x2="1195" y2="382" stroke="#CBD5E1" stroke-width="1.5"/>

  <text x="635" y="420" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="28" font-weight="bold" fill="#0F4C81">2. 磁化强度保持与前驱体限定</text>
  <text x="635" y="463" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="28" fill="#334155">原文室温±20 kOe下母合金条带与粉末</text>
  <text x="635" y="506" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="28" fill="#334155">饱和磁化强度Ms基本保持恒定。</text>
  <text x="635" y="549" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="28" fill="#334155">该文FeSiBCuNb为非晶前驱体，非纳米晶。</text>

  <line x1="635" y1="580" x2="1195" y2="580" stroke="#CBD5E1" stroke-width="1.5"/>

  <text x="635" y="618" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="22" fill="#64748B">注：弥散峰证实主体非晶，不推断全能量100%非晶，</text>
  <text x="635" y="646" font-family="'Microsoft YaHei', 'PingFang SC', sans-serif" font-size="22" fill="#64748B">亦不代表单颗粒微观特征可作为总体均值。</text>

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

    print("Successfully generated 3 SVG files with polished direct attributes.")

    # Render PNG previews and multi-page PDF using PyMuPDF
    pdf_path = os.path.join(base_dir, "F_evidence_charts_revision_01.pdf")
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
    csv_path = os.path.join(data_dir, "revision_01_charts_data.csv")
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
Slide_02,SMC_Core_Loss,FeSiB-SS,Core_Loss_Pcv,59.1,mW/cm3,100 kHz 50 mT; 1wt% resin; 800MPa; 150C/1h+400C/1h,Liu2024 JMPT p8 Fig 5f
Slide_02,SMC_Core_Loss,FeSiBCuNb-SS,Core_Loss_Pcv,70.1,mW/cm3,100 kHz 50 mT; 1wt% resin; 800MPa; 150C/1h+400C/1h,Liu2024 JMPT p8 Fig 5f
Slide_02,SMC_Core_Loss,FeSi-SS,Core_Loss_Pcv,122.6,mW/cm3,100 kHz 50 mT; 1wt% resin; 800MPa; 150C/1h+400C/1h,Liu2024 JMPT p8 Fig 5f
Slide_03,Raw_XRD_Evidence,FeSiB,Phase_State,Amorphous_diffuse_halo,-,2.52 mJ discharge spark erosion,Liu2024 JMPT p9 Fig 5a
Slide_03,Raw_XRD_Evidence,FeSiBCuNb,Phase_State,Amorphous_diffuse_halo,-,2.52 mJ discharge spark erosion,Liu2024 JMPT p9 Fig 5a
Slide_03,Raw_XRD_Evidence,FeSi,Phase_State,Crystalline_bcc_peaks,-,2.52 mJ discharge spark erosion,Liu2024 JMPT p9 Fig 5a
""")
    print(f"Saved verified data CSV: {csv_path}")

    # Generate Markdown Provenance
    sources_doc = os.path.join(sources_dir, "revision_01_sources.md")
    with open(sources_doc, "w", encoding="utf-8") as f:
        f.write("""# Batch F Revision 01: 证据大图来源与数据核验报告

## 一、修订背景与执行边界
根据 `output/20261101_bachelor-alloy-selection/review/round-1100/repair-F.md` 及 `CRITICAL-CORRECTIONS.md` 指令：
1. **保留旧稿**：完整保留原 24 页初稿（`F-evidence-charts/` 原目录），不覆盖、不删除原初稿。
2. **独立重做**：于 `F-evidence-charts/revision_01/` 重新制作 3 张独立核心证据大图。
3. **彻底纠偏**：
   - 彻底删除 Slide 2 中未经核验且与原图不符的密度数值（5.61、5.58、5.53 g/cm³）。
   - 彻底删除非必要且存在歧义的 FeSiB-LS 84.5（原文图示实为 150.3 mW/cm³）数据。
   - Slide 3 严禁绘制伪造的矢量 XRD 曲线，直接裁剪并嵌入 Liu2024 论文 Page 9 Fig. 5(a) 原始高清实验子图（完整保留坐标轴、标尺、曲线与图例）。
   - 严禁出现“保证100%全非晶”、“未析出任何纳米晶”、“极低试错成本”等学术不严谨表述。
   - 明确指出实验中 FeSiBCuNb 为未经退火的**非晶前驱体**状态，而非经受控退火析出纳米晶粒的 FINEMET 状态。
   - 主要正文严格控制在 120 汉字以内，大幅留白，以证据大图为视觉主体。
   - 严格遵循字号规范：标题 40px、正文 28px、轴标签/图例/数值 callout ≥ 24px、来源脚注 20px、右上角北航校徽。

---

## 二、页面数据核实与来源定位

### 1. Slide 1: FeSiB单脉冲放电能量与粉末粒径(D50/D99)实测关联
- **文献出处**：Liu et al., *Synthesis of small-sized spherical Fe-based amorphous powders with insulating nanolayer from ribbon*, Journal of Materials Processing Technology 333 (2024) 118610, pp. 4–5, Table 1 及 Fig. 2.
- **核准实验数据**：
  - 单脉冲放电能量 $E = 1.08\\text{ mJ}$ 时：$D_{50} = 3.9\\,\\mu\\text{m}$, $D_{99} = 12.5\\,\\mu\\text{m}$
  - 单脉冲放电能量 $E = 1.56\\text{ mJ}$ 时：$D_{50} = 4.5\\,\\mu\\text{m}$, $D_{99} = 14.3\\,\\mu\\text{m}$
  - 单脉冲放电能量 $E = 1.98\\text{ mJ}$ 时：$D_{50} = 5.0\\,\\mu\\text{m}$, $D_{99} = 15.8\\,\\mu\\text{m}$
  - 单脉冲放电能量 $E = 2.52\\text{ mJ}$ 时：$D_{50} = 5.9\\,\\mu\\text{m}$, $D_{99} = 17.7\\,\\mu\\text{m}$
- **科学说明与定义**：
  - $D_{99}$ 严格定义为粉体累计体积分数达到 99% 的名义粒径，而非粉体中绝对最大单颗粒尺寸。
  - 数据规律明确显示：随单脉冲放电能量降低，放电通道熔蚀液滴尺度明显收缩，能够稳定获得数微米级微细粉末。
  - 剔除了多余的外推拟合、经验公式和先入为主的特定能量强制推荐。

### 2. Slide 2: 同工艺非晶软磁粉芯体积损耗对比 (100 kHz, 50 mT)
- **文献出处**：Liu et al., JMPT 333 (2024) 118610, p. 8, Fig. 5(f).
- **制备与成型工艺参数**：
  - 绝缘层：$1\\text{ wt.\\%}$ 酚醛树脂包覆；
  - 压制：800 MPa 冷压成型；
  - 退火：高纯 $\\text{N}_2$ 保护下，经 $150^\\circ\\text{C} \\times 1\\text{ h}$ 初步固化后进行 $400^\\circ\\text{C} \\times 1\\text{ h}$ 释应力退火。
- **核准体积损耗数据 ($100\\text{ kHz}, 50\\text{ mT}$)**：
  - **FeSiB-SS (微细非晶粉芯)**：$59.1\\text{ mW/cm}^3$
  - **FeSiBCuNb-SS (非晶前驱体粉芯)**：$70.1\\text{ mW/cm}^3$
  - **晶态 FeSi-SS (工业晶态对照组)**：$122.6\\text{ mW/cm}^3$
- **纠偏与边界说明**：
  - 剔除了错误且不必要的成型密度数值与 LS 数据。
  - 明确指出各粉体虽然成型与退火工艺相同，但不同材料颗粒级配与压制生坯密度仍有客观物理差异，此损耗对比反映该特定工艺下的粉芯实测损耗排序，不证明成分独立因果关系，亦不否定经过针对性纳米晶化退火优化后的 FINEMET 合金性能。

### 3. Slide 3: 2.52 mJ 放电粉末原始 XRD 衍射谱与非晶态确证
- **文献出处**：Liu et al., JMPT 333 (2024) 118610, pp. 8–9, Fig. 5(a) 及正文描述.
- **图表真实性**：直接提取自论文 PDF 原始位图，未做任何人工重绘或伪造曲线。
- **实验实测结论**：
  - 经 $2.52 \\times 10^{-3}\\text{ J}$ 较大放电能量制得的 FeSiB 与 FeSiBCuNb 粉末，其 XRD 衍射谱均与母合金条带高度一致，呈现宽阔平缓的弥散馒头峰，未检测到尖锐布拉格衍射峰。
  - 对照组 FeSi 晶态合金粉末与母合金条带则呈现尖锐 bcc 晶相衍射峰。
  - 原文在室温 $\\pm 20\\text{ kOe}$ 外加磁场下的磁滞回线测试表明，放电制粉后条带与粉末的饱和磁化强度 $M_s$ 基本保持恒定。
  - 严谨声明：该实验中 FeSiBCuNb 处于未退火状态（即非晶前驱体），并未进行常规的纳米晶析出热处理；本证据仅证明电蚀制粉过程保留了母合金非晶态特征，不外推“全能量 100% 非晶”。

---

## 三、文件输出清单
- `svg/01_energy_vs_particle_size.svg`：单脉冲放电能量与粒径实测关联源 SVG
- `svg/02_smc_core_loss_comparison.svg`：同工艺非晶软磁粉芯体积损耗对比源 SVG
- `svg/03_raw_xrd_phase_evidence.svg`：2.52 mJ 原始 XRD 衍射谱与非晶态判定源 SVG
- `previews/01_energy_vs_particle_size.png`：高清渲染预览图（2667×1500）
- `previews/02_smc_core_loss_comparison.png`：高清渲染预览图（2667×1500）
- `previews/03_raw_xrd_phase_evidence.png`：高清渲染预览图（2667×1500）
- `F_evidence_charts_revision_01.pdf`：高质量 3 页矢量合订 PDF
- `data/revision_01_charts_data.csv`：核准数据表
- `images/liu2024_fig5a_xrd.png`：论文原始 Fig. 5(a) 高清子图
- `images/buaa_logo.png`：北航校徽素材
""")
    print(f"Saved provenance report: {sources_doc}")

    # Generate README.md
    readme_path = os.path.join(base_dir, "README.md")
    with open(readme_path, "w", encoding="utf-8") as f:
        f.write("""# 批次 F 首轮修订稿 (Revision 01)

本目录为严格按照 `output/20261101_bachelor-alloy-selection/review/round-1100/repair-F.md` 及 `CRITICAL-CORRECTIONS.md` 重做的 3 张核心大图证据候选，原 24 页初稿保留在父目录中。

## 产物结构
- `svg/`：标准矢量源文件，字号严格换算（标题40px、正文28px、轴图例≥24px、脚注20px），不含伪造曲线，供 Codex 统一导出 PPTX。
- `previews/`：高清像素级渲染预览图。
- `F_evidence_charts_revision_01.pdf`：3 页高质量矢量 PDF 预览文件。
- `data/`：核验数据表（CSV）。
- `sources/`：文献定位、字号换算与科学边界核实报告。
- `images/`：论文 Fig 5(a) 原始高清截取图及北航校徽。

## 修正要点落实
1. **Slide 1 (放电能量与粒径)**：实测双曲线/点线图占主幅，标明 $D_{99}$ 累计 99% 体积分数物理定义，无多余拟合推算，正文 < 120 汉字。
2. **Slide 2 (粉芯损耗对比)**：大图横向条形图，彻底删除 84.5 LS 与生坯密度错误数据，标明统一制备退火条件与粒度/密度差异干扰限定，正文 < 120 汉字。
3. **Slide 3 (原始 XRD 实验确证)**：直接嵌入 Liu2024 Fig 5(a) 原始子图，真实无伪造；清晰阐释弥散峰、室温 $M_s$ 保持及 FeSiBCuNb 纯非晶前驱体限定，正文 < 120 汉字。
""")
    print(f"Saved README: {readme_path}")

if __name__ == "__main__":
    main()
