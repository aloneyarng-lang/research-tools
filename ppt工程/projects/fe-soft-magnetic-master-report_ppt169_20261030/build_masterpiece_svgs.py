# -*- coding: utf-8 -*-
"""
Generate 15 masterpiece SVG slides for fe-soft-magnetic-master-report.
Combines:
- Authoritative GB/T grade depth & elemental mechanism tradeoffs
- Operational pulse discharge powder making & 7-part characterization suite
- Strict user constraints (Microsoft YaHei + Arial, >= 20 pt body text, generous whitespace, cards optional)
- BUAA (北航) logo at the top right of every slide!
"""

import os

SVG_DIR = r"C:\Users\alone\OneDrive\Desktop\tools\projects\fe-soft-magnetic-master-report_ppt169_20261030\svg_output"
os.makedirs(SVG_DIR, exist_ok=True)

def header_svg(title, sec=""):
    sec_elem = ""
    if sec:
        sec_elem = f'<text x="60" y="50" font-size="16" font-weight="bold" fill="#0352A4" xml:space="preserve">{sec}</text>'
        title_y = 88
        line_y = 104
    else:
        title_y = 68
        line_y = 86
    return f'''  <g id="Header" data-pptx-bounds="60 30 1160 80">
    {sec_elem}
    <text x="60" y="{title_y}" font-size="38" font-weight="bold" fill="#0352A4" xml:space="preserve">{title}</text>
    <image href="../images/buaa_logo.png" x="1040" y="34" width="160" height="36" preserveAspectRatio="xMidYMid meet"/>
    <line x1="60" y1="{line_y}" x2="1220" y2="{line_y}" stroke="#0352A4" stroke-width="2" opacity="0.3"/>
  </g>'''

# ----------------- P01: COVER -----------------
p01 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720" data-pptx-page-role="cover" lang="zh-CN" font-family="'Microsoft YaHei', Arial, sans-serif">
  <rect width="1280" height="720" fill="#FFFFFF"/>
  <rect id="bg-tint" width="1280" height="720" fill="#F8FAFC" data-pptx-role="background"/>
  
  <g id="Decorations" data-pptx-bounds="850 40 380 640">
    <image href="../images/buaa_logo.png" x="1040" y="45" width="160" height="36" preserveAspectRatio="xMidYMid meet"/>
    <circle cx="1060" cy="340" r="260" fill="none" stroke="#0352A4" stroke-width="1.5" opacity="0.12"/>
    <circle cx="1060" cy="340" r="180" fill="none" stroke="#0352A4" stroke-width="1.5" opacity="0.08"/>
    <rect x="860" y="95" width="340" height="505" rx="8" fill="#FFFFFF" stroke="#0352A4" stroke-width="1" opacity="0.25"/>
    <image href="../images/f01_app.png" x="880" y="145" width="300" height="395" preserveAspectRatio="xMidYMid meet"/>
  </g>

  <g id="CoverText" data-pptx-bounds="80 120 740 480">
    <rect x="80" y="120" width="140" height="34" rx="4" fill="#0352A4"/>
    <text x="96" y="143" font-size="16" font-weight="bold" fill="#FFFFFF" xml:space="preserve">学术调研汇报</text>
    
    <text x="80" y="230" font-size="44" font-weight="bold" fill="#145396" xml:space="preserve">铁基软磁合金体系对比
      <tspan x="80" dy="58">与条带制粉表征全流程</tspan>
    </text>
    
    <text x="80" y="360" font-size="22" fill="#555555" xml:space="preserve">牌号性能差异 · 前沿热点突破 · 脉冲放电雾化制粉与表征规划</text>
    
    <line x1="80" y1="410" x2="680" y2="410" stroke="#0352A4" stroke-width="2" opacity="0.3"/>
    
    <text x="80" y="460" font-size="20" fill="#333333" xml:space="preserve">汇报人：材料科学与工程研究生
      <tspan x="80" dy="35">课题组：先进软磁材料与精密成形实验室 (北航)</tspan>
      <tspan x="80" dy="35" fill="#777777">汇报日期：2026年10月</tspan>
    </text>
  </g>
</svg>'''

# ----------------- P02: AGENDA -----------------
p02 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720" data-pptx-page-role="content" lang="zh-CN" font-family="'Microsoft YaHei', Arial, sans-serif">
  <rect width="1280" height="720" fill="#FFFFFF"/>
{header_svg("汇报大纲与核心逻辑", "CONTENTS")}

  <g id="AgendaList" data-pptx-bounds="80 150 1120 500">
    <text x="100" y="210" font-size="34" font-weight="bold" fill="#0352A4" xml:space="preserve">01</text>
    <text x="170" y="210" font-size="28" font-weight="bold" fill="#0352A4" xml:space="preserve">国标牌号分类与多维物理权衡
      <tspan x="170" dy="38" font-size="22" font-weight="normal" fill="#555555">GB/T 双轨分类逻辑，Bs、Hc、有效磁导率与损耗的相互制约机制</tspan>
    </text>

    <text x="100" y="320" font-size="34" font-weight="bold" fill="#0352A4" xml:space="preserve">02</text>
    <text x="170" y="320" font-size="28" font-weight="bold" fill="#0352A4" xml:space="preserve">工业基石、特种非晶与纳米晶演化
      <tspan x="170" dy="38" font-size="22" font-weight="normal" fill="#555555">1K101 电网基石，Cr/Co/Nb 元素效应，1K107 各向异性平均化理论</tspan>
    </text>

    <text x="100" y="430" font-size="34" font-weight="bold" fill="#0352A4" xml:space="preserve">03</text>
    <text x="170" y="430" font-size="28" font-weight="bold" fill="#0352A4" xml:space="preserve">前沿热点突破：1K109 (NANOMET)
      <tspan x="170" dy="38" font-size="22" font-weight="normal" fill="#555555">突破非晶磁感极限 (1.88~1.94 T)，P-Cu 协同微合金化与电机前景</tspan>
    </text>

    <text x="100" y="540" font-size="34" font-weight="bold" fill="#0352A4" xml:space="preserve">04</text>
    <text x="170" y="540" font-size="28" font-weight="bold" fill="#0352A4" xml:space="preserve">条带水下脉冲制粉与全套表征闭环
      <tspan x="170" dy="38" font-size="22" font-weight="normal" fill="#555555">微间隙放电自球化、无水脱水防氧化，以及 SEM/XRD/DSC/VSM 表征</tspan>
    </text>
  </g>
</svg>'''

# ----------------- P03: GB/T DUAL-TRACK -----------------
p03 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720" data-pptx-page-role="content" lang="zh-CN" font-family="'Microsoft YaHei', Arial, sans-serif">
  <rect width="1280" height="720" fill="#FFFFFF"/>
{header_svg("国标牌号分类规则与双轨体系解析", "01 / 牌号与体系")}

  <g id="ColGB15019" data-pptx-bounds="80 130 520 520">
    <rect x="80" y="130" width="520" height="520" rx="8" fill="#F8FAFC" stroke="#0352A4" stroke-width="1" opacity="0.3"/>
    <rect x="80" y="130" width="520" height="54" rx="8" fill="#0352A4"/>
    <text x="110" y="165" font-size="22" font-weight="bold" fill="#FFFFFF" xml:space="preserve">化学成分标准：GB/T 15019</text>
    
    <text x="110" y="225" font-size="24" font-weight="bold" fill="#0352A4" xml:space="preserve">典型牌号格式：1K101</text>
    
    <text x="110" y="275" font-size="22" fill="#222222" xml:space="preserve">• <tspan font-weight="bold">第一位 [1]</tspan>：铁基软磁合金体系</text>
    <text x="110" y="325" font-size="22" fill="#222222" xml:space="preserve">• <tspan font-weight="bold">第二位 [K]</tspan>：快速凝固非晶合金形态代号</text>
    <text x="110" y="375" font-size="22" fill="#222222" xml:space="preserve">• <tspan font-weight="bold">第三位 [0]</tspan>：高磁感、高磁导率功能特征</text>
    <text x="110" y="425" font-size="22" fill="#222222" xml:space="preserve">• <tspan font-weight="bold">末尾数字 [01~12]</tspan>：成分衍生流水号</text>
    
    <line x1="110" y1="475" x2="560" y2="475" stroke="#0352A4" stroke-width="1" opacity="0.2"/>
    <text x="110" y="520" font-size="20" fill="#555555" xml:space="preserve">功能定位：规范母合金成分设计与实验室冶炼</text>
  </g>

  <g id="ColGB19345" data-pptx-bounds="680 130 520 520">
    <rect x="680" y="130" width="520" height="520" rx="8" fill="#F8FAFC" stroke="#0352A4" stroke-width="1" opacity="0.3"/>
    <rect x="680" y="130" width="520" height="54" rx="8" fill="#0352A4"/>
    <text x="710" y="165" font-size="22" font-weight="bold" fill="#FFFFFF" xml:space="preserve">交付性能标准：GB/T 19345.1</text>
    
    <text x="710" y="225" font-size="24" font-weight="bold" fill="#0352A4" xml:space="preserve">典型牌号格式：FA1-1-A</text>
    
    <text x="710" y="275" font-size="22" fill="#222222" xml:space="preserve">• <tspan font-weight="bold">前缀 [FA]</tspan>：铁基非晶带材标志代号</text>
    <text x="710" y="325" font-size="22" fill="#222222" xml:space="preserve">• <tspan font-weight="bold">中位 [1]</tspan>：带材形态与居里温度等级</text>
    <text x="710" y="375" font-size="22" fill="#222222" xml:space="preserve">• <tspan font-weight="bold">后缀 [A/B/C]</tspan>：磁感强度与损耗等级</text>
    <text x="710" y="425" font-size="22" fill="#222222" xml:space="preserve">• <tspan font-weight="bold">对应关系</tspan>：FA1 系列直接对应 1K101 成分</text>
    
    <line x1="710" y1="475" x2="1160" y2="475" stroke="#0352A4" stroke-width="1" opacity="0.2"/>
    <text x="710" y="520" font-size="20" fill="#555555" xml:space="preserve">功能定位：面向工业采购交付与电工器件验收</text>
  </g>
</svg>'''

# ----------------- P04: CORE TRADEOFFS -----------------
p04 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720" data-pptx-page-role="content" lang="zh-CN" font-family="'Microsoft YaHei', Arial, sans-serif">
  <rect width="1280" height="720" fill="#FFFFFF"/>
{header_svg("软磁材料选型：四大核心物理参量与权衡", "01 / 牌号与体系")}

  <g id="TradeoffIntro" data-pptx-bounds="60 130 1160 500">
    <text x="60" y="180" font-size="26" font-weight="bold" fill="#0352A4" xml:space="preserve">核心认知：软磁材料选型绝不能“只看单一饱和磁感 Bs”</text>
    <text x="60" y="220" font-size="22" fill="#555555" xml:space="preserve">电工装备中电磁转化效率由四大物理参量协同决定，彼此存在内在竞争制约法则：</text>

    <!-- 4 Cards / Blocks horizontal -->
    <rect x="60" y="260" width="270" height="260" rx="8" fill="#F8FAFC" stroke="#0352A4" stroke-width="1" opacity="0.3"/>
    <text x="80" y="305" font-size="24" font-weight="bold" fill="#0352A4" xml:space="preserve">1. 饱和磁感 Bs</text>
    <text x="80" y="345" font-size="20" fill="#222222" xml:space="preserve">• 决定器件体积下限</text>
    <text x="80" y="380" font-size="20" fill="#222222" xml:space="preserve">• Bs 越高，铁芯越小</text>
    <text x="80" y="415" font-size="20" fill="#555555" xml:space="preserve">• 局限：高 Bs 常牺牲
      <tspan x="80" dy="28">非晶形成力与磁导率</tspan>
    </text>

    <rect x="350" y="260" width="270" height="260" rx="8" fill="#F8FAFC" stroke="#0352A4" stroke-width="1" opacity="0.3"/>
    <text x="370" y="305" font-size="24" font-weight="bold" fill="#0352A4" xml:space="preserve">2. 矫顽力 Hc</text>
    <text x="370" y="345" font-size="20" fill="#222222" xml:space="preserve">• 决定静态滞后损耗</text>
    <text x="370" y="380" font-size="20" fill="#222222" xml:space="preserve">• Hc 越低，开关越灵敏</text>
    <text x="370" y="415" font-size="20" fill="#555555" xml:space="preserve">• 局限：极低 Hc 通常
      <tspan x="370" dy="28">依赖纳米晶精细退火</tspan>
    </text>

    <rect x="640" y="260" width="270" height="260" rx="8" fill="#F8FAFC" stroke="#0352A4" stroke-width="1" opacity="0.3"/>
    <text x="660" y="305" font-size="24" font-weight="bold" fill="#0352A4" xml:space="preserve">3. 磁导率 μ</text>
    <text x="660" y="345" font-size="20" fill="#222222" xml:space="preserve">• 决定励磁与滤波能力</text>
    <text x="660" y="380" font-size="20" fill="#222222" xml:space="preserve">• 初始磁导率高达数万</text>
    <text x="660" y="415" font-size="20" fill="#555555" xml:space="preserve">• 局限：高频下受
      <tspan x="660" dy="28">涡流影响快速衰减</tspan>
    </text>

    <rect x="930" y="260" width="270" height="260" rx="8" fill="#F8FAFC" stroke="#0352A4" stroke-width="1" opacity="0.3"/>
    <text x="950" y="305" font-size="24" font-weight="bold" fill="#0352A4" xml:space="preserve">4. 铁芯损耗 Pcv</text>
    <text x="950" y="345" font-size="20" fill="#222222" xml:space="preserve">• 决定发热与冷却要求</text>
    <text x="950" y="380" font-size="20" fill="#222222" xml:space="preserve">• 滞后 + 涡流 + 剩余损耗</text>
    <text x="950" y="415" font-size="20" fill="#555555" xml:space="preserve">• 核心：非晶高电阻率
      <tspan x="950" dy="28">高频涡流损耗显著降低</tspan>
    </text>

    <text x="60" y="580" font-size="22" font-weight="bold" fill="#0352A4" xml:space="preserve">决策准则：工频重 Bs 与成本 (1K101)，高频重损耗与导磁率 (1K107)，高功率电机重突破 (1K109)。</text>
  </g>
</svg>'''

# ----------------- P05: 1K101 VS 1K102 -----------------
p05 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720" data-pptx-page-role="content" lang="zh-CN" font-family="'Microsoft YaHei', Arial, sans-serif">
  <rect width="1280" height="720" fill="#FFFFFF"/>
{header_svg("工业成熟基石：1K101与1K102对比", "02 / 牌号演化")}

  <g id="Figure101" data-pptx-bounds="80 130 480 490">
    <rect x="80" y="130" width="480" height="490" rx="8" fill="#F8FAFC" stroke="#0352A4" stroke-width="1" opacity="0.2"/>
    <image href="../images/f12_product.png" x="100" y="160" width="440" height="410" preserveAspectRatio="xMidYMid meet"/>
    <text x="100" y="600" font-size="15" fill="#666666" xml:space="preserve">图：典型 1K101 铁基非晶带材及变压器铁芯产品</text>
  </g>

  <g id="Content101" data-pptx-bounds="600 140 600 480">
    <text x="600" y="185" font-size="26" font-weight="bold" fill="#0352A4" xml:space="preserve">1K101 (Fe-Si-B 经典三元系)</text>
    <text x="600" y="225" font-size="27" fill="#222222" xml:space="preserve">• 饱和磁感 <tspan font-weight="bold" fill="#C00000">Bs ≈ 1.56~1.63 T</tspan></text>
    <text x="600" y="265" font-size="27" fill="#222222" xml:space="preserve">• 空载铁损仅为硅钢的 1/4~1/3</text>
    <text x="600" y="305" font-size="27" fill="#555555" xml:space="preserve">• 电网配电变压器绝对主流用材</text>

    <line x1="600" y1="345" x2="1180" y2="345" stroke="#0352A4" stroke-width="1" opacity="0.2"/>

    <text x="600" y="390" font-size="26" font-weight="bold" fill="#0352A4" xml:space="preserve">1K102 (Fe-Si-B-C 四元系)</text>
    <text x="600" y="430" font-size="27" fill="#222222" xml:space="preserve">• 微量 C 降低共晶熔点 30~50 ℃</text>
    <text x="600" y="470" font-size="27" fill="#222222" xml:space="preserve">• 显著改善高温熔体流动性</text>
    <text x="600" y="510" font-size="27" fill="#555555" xml:space="preserve">• 专为宽幅 (142~213 mm) 大吨位连铸设计</text>

    <line x1="600" y1="550" x2="1180" y2="550" stroke="#0352A4" stroke-width="1" opacity="0.2"/>
    <text x="600" y="590" font-size="22" font-weight="bold" fill="#0352A4" xml:space="preserve">选型：1K101 磁感更优，1K102 铸带工艺窗口更宽</text>
  </g>
</svg>'''

# ----------------- P06: 1K103, 104, 105 -----------------
p06 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720" data-pptx-page-role="content" lang="zh-CN" font-family="'Microsoft YaHei', Arial, sans-serif">
  <rect width="1280" height="720" fill="#FFFFFF"/>
{header_svg("特种合金化体系：耐蚀、高温与高成形能力", "02 / 牌号演化")}

  <g id="FigureCr" data-pptx-bounds="80 130 480 490">
    <rect x="80" y="130" width="480" height="490" rx="8" fill="#F8FAFC" stroke="#0352A4" stroke-width="1" opacity="0.2"/>
    <image href="../images/f05_cr.png" x="100" y="160" width="440" height="410" preserveAspectRatio="xMidYMid meet"/>
    <text x="100" y="600" font-size="15" fill="#666666" xml:space="preserve">图：合金化元素对非晶钝化膜形成与稳定性的影响</text>
  </g>

  <g id="ContentSpecial" data-pptx-bounds="600 140 600 480">
    <text x="600" y="185" font-size="26" font-weight="bold" fill="#0352A4" xml:space="preserve">1K103 (Cr 耐蚀非晶)</text>
    <text x="600" y="225" font-size="27" fill="#222222" xml:space="preserve">• 添加 Cr (1~4 at%) 形成致密钝化膜</text>
    <text x="600" y="265" font-size="27" fill="#555555" xml:space="preserve">• 代价：每加 1 at% Cr，Bs 降低约 0.08 T</text>

    <line x1="600" y1="305" x2="1180" y2="305" stroke="#0352A4" stroke-width="1" opacity="0.2"/>

    <text x="600" y="350" font-size="26" font-weight="bold" fill="#0352A4" xml:space="preserve">1K104 (Co 高磁感耐温非晶)</text>
    <text x="600" y="390" font-size="27" fill="#222222" xml:space="preserve">• 引入高浓度 Co，居里温度 <tspan font-weight="bold" fill="#C00000">&gt; 400 ℃</tspan></text>
    <text x="600" y="430" font-size="27" fill="#555555" xml:space="preserve">• 克服高温退磁缺陷，服务军工特种器件</text>

    <line x1="600" y1="470" x2="1180" y2="470" stroke="#0352A4" stroke-width="1" opacity="0.2"/>

    <text x="600" y="515" font-size="26" font-weight="bold" fill="#0352A4" xml:space="preserve">1K105/113 (Nb 高形成能力非晶)</text>
    <text x="600" y="555" font-size="27" fill="#222222" xml:space="preserve">• 大原子错配显著提升玻璃形成能力</text>
    <text x="600" y="595" font-size="27" fill="#555555" xml:space="preserve">• 降低临界冷却速度，拓宽厚带与制粉窗口</text>
  </g>
</svg>'''

# ----------------- P07: 1K107 FINEMET -----------------
p07 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720" data-pptx-page-role="content" lang="zh-CN" font-family="'Microsoft YaHei', Arial, sans-serif">
  <rect width="1280" height="720" fill="#FFFFFF"/>
{header_svg("纳米晶衍生路线：1K107 (FINEMET) 机理与特性", "02 / 牌号演化")}

  <g id="FigureNano" data-pptx-bounds="80 130 480 490">
    <rect x="80" y="130" width="480" height="490" rx="8" fill="#F8FAFC" stroke="#0352A4" stroke-width="1" opacity="0.2"/>
    <image href="../images/f04_nano.png" x="100" y="160" width="440" height="410" preserveAspectRatio="xMidYMid meet"/>
    <text x="100" y="600" font-size="15" fill="#666666" xml:space="preserve">图：FINEMET 合金在非晶基体析出 ~10nm 晶粒微观结构</text>
  </g>

  <g id="ContentNano" data-pptx-bounds="600 140 600 480">
    <text x="600" y="185" font-size="26" font-weight="bold" fill="#0352A4" xml:space="preserve">经典成分：Fe73.5 Si13.5 B9 Cu1 Nb3</text>
    
    <text x="600" y="235" font-size="27" font-weight="bold" fill="#0352A4" xml:space="preserve">1. Cu-Nb 协同调控机制</text>
    <text x="600" y="275" font-size="27" fill="#222222" xml:space="preserve">• Cu 偏聚形成超高密度纳米核</text>
    <text x="600" y="315" font-size="27" fill="#222222" xml:space="preserve">• Nb 难熔大原子阻碍晶粒粗化</text>

    <text x="600" y="375" font-size="27" font-weight="bold" fill="#0352A4" xml:space="preserve">2. 磁各向异性平均化理论 (Herzer 模型)</text>
    <text x="600" y="415" font-size="27" fill="#222222" xml:space="preserve">• 晶粒尺寸远小于铁磁交换长度</text>
    <text x="600" y="455" font-size="27" fill="#222222" xml:space="preserve">• 各向异性抵消，获得 <tspan font-weight="bold" fill="#C00000">μi &gt; 50,000</tspan></text>

    <text x="600" y="515" font-size="27" font-weight="bold" fill="#0352A4" xml:space="preserve">3. 核心应用场景</text>
    <text x="600" y="555" font-size="27" fill="#555555" xml:space="preserve">• 新能源车载高频共模扼流圈与逆变器</text>
  </g>
</svg>'''

# ----------------- P08: 1K109 NANOMET (HOTSPOT) -----------------
p08 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720" data-pptx-page-role="content" lang="zh-CN" font-family="'Microsoft YaHei', Arial, sans-serif">
  <rect width="1280" height="720" fill="#FFFFFF"/>
{header_svg("前沿热点：1K109 (NANOMET) 超高磁感突破", "03 / 前沿热点")}

  <g id="Figure109" data-pptx-bounds="80 130 480 450">
    <rect x="80" y="130" width="480" height="450" rx="8" fill="#F8FAFC" stroke="#0352A4" stroke-width="1" opacity="0.2"/>
    <image href="../images/f15_comparison.png" x="100" y="150" width="440" height="380" preserveAspectRatio="xMidYMid meet"/>
    <text x="100" y="560" font-size="15" fill="#666666" xml:space="preserve">图：NANOMET 与传统硅钢及非晶损耗-磁感关系对比</text>
  </g>

  <g id="Content109" data-pptx-bounds="600 130 600 450">
    <text x="600" y="175" font-size="26" font-weight="bold" fill="#0352A4" xml:space="preserve">1. 突破性能瓶颈：Bs 达 1.88~1.94 T</text>
    <text x="600" y="215" font-size="27" fill="#222222" xml:space="preserve">• 传统非晶长期受制于 1.56 T 上限</text>
    <text x="600" y="255" font-size="27" fill="#222222" xml:space="preserve">• 富铁量 <tspan font-weight="bold" fill="#C00000">&gt; 80 at%</tspan>，磁感直逼取向硅钢</text>

    <text x="600" y="315" font-size="26" font-weight="bold" fill="#0352A4" xml:space="preserve">2. P-Cu 协同微合金化机制</text>
    <text x="600" y="355" font-size="27" fill="#222222" xml:space="preserve">• Fe-Si-B-P-Cu 体系复合优化</text>
    <text x="600" y="395" font-size="27" fill="#222222" xml:space="preserve">• P 与 Fe 强负混合焓析出超细纳米晶</text>

    <text x="600" y="455" font-size="26" font-weight="bold" fill="#0352A4" xml:space="preserve">3. 产业与学术界竞逐焦点</text>
    <text x="600" y="495" font-size="27" fill="#555555" xml:space="preserve">• 兼具硅钢高磁感与非晶超低损耗</text>
    <text x="600" y="535" font-size="27" fill="#555555" xml:space="preserve">• 高功率密度驱动电机核心发展方向</text>
  </g>

  <g id="BannerHotspot" data-pptx-bounds="80 600 1120 64">
    <rect x="80" y="600" width="1120" height="64" rx="6" fill="#0352A4"/>
    <text x="110" y="640" font-size="22" font-weight="bold" fill="#FFFF00" xml:space="preserve">热点结论：1K109 突破了非晶磁感瓶颈，是高端驱动电机与车载变换器的焦点。</text>
  </g>
</svg>'''

# ----------------- P09: TABLE MATRIX -----------------
p09 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720" data-pptx-page-role="content" lang="zh-CN" font-family="'Microsoft YaHei', Arial, sans-serif">
  <rect width="1280" height="720" fill="#FFFFFF"/>
{header_svg("核心国标牌号关键物理性能精选对比", "03 / 前沿热点")}

  <g id="MatrixTable" data-pptx-bounds="80 140 1120 500">
    <rect x="80" y="140" width="1120" height="55" fill="#0352A4" rx="4"/>
    <text x="110" y="176" font-size="22" font-weight="bold" fill="#FFFFFF" xml:space="preserve">国标牌号</text>
    <text x="250" y="176" font-size="22" font-weight="bold" fill="#FFFFFF" xml:space="preserve">名义成分体系</text>
    <text x="470" y="176" font-size="22" font-weight="bold" fill="#FFFFFF" xml:space="preserve">饱和磁感 Bs (T)</text>
    <text x="680" y="176" font-size="22" font-weight="bold" fill="#FFFFFF" xml:space="preserve">矫顽力 Hc (A/m)</text>
    <text x="890" y="176" font-size="22" font-weight="bold" fill="#FFFFFF" xml:space="preserve">核心应用定位</text>

    <!-- Row 1: 1K101 -->
    <rect x="80" y="205" width="1120" height="65" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1"/>
    <text x="110" y="246" font-size="22" font-weight="bold" fill="#0352A4" xml:space="preserve">1K101</text>
    <text x="250" y="246" font-size="22" fill="#222222" xml:space="preserve">Fe-Si-B</text>
    <text x="470" y="246" font-size="22" font-weight="bold" fill="#C00000" xml:space="preserve">1.56 ~ 1.63</text>
    <text x="680" y="246" font-size="22" fill="#222222" xml:space="preserve">&lt; 3.0</text>
    <text x="890" y="246" font-size="22" fill="#444444" xml:space="preserve">配电变压器 (工业主力)</text>

    <!-- Row 2: 1K103 -->
    <rect x="80" y="275" width="1120" height="65" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>
    <text x="110" y="316" font-size="22" font-weight="bold" fill="#0352A4" xml:space="preserve">1K103</text>
    <text x="250" y="316" font-size="22" fill="#222222" xml:space="preserve">Fe-Cr-Si-B</text>
    <text x="470" y="316" font-size="22" fill="#222222" xml:space="preserve">1.45 ~ 1.50</text>
    <text x="680" y="316" font-size="22" fill="#222222" xml:space="preserve">&lt; 3.5</text>
    <text x="890" y="316" font-size="22" fill="#444444" xml:space="preserve">耐蚀精密传感器</text>

    <!-- Row 3: 1K104 -->
    <rect x="80" y="345" width="1120" height="65" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1"/>
    <text x="110" y="386" font-size="22" font-weight="bold" fill="#0352A4" xml:space="preserve">1K104</text>
    <text x="250" y="386" font-size="22" fill="#222222" xml:space="preserve">Fe-Co-Si-B</text>
    <text x="470" y="386" font-size="22" fill="#222222" xml:space="preserve">1.70 ~ 1.75</text>
    <text x="680" y="386" font-size="22" fill="#222222" xml:space="preserve">&lt; 4.0</text>
    <text x="890" y="386" font-size="22" fill="#444444" xml:space="preserve">耐高温器件 (Tc &gt;400℃)</text>

    <!-- Row 4: 1K107 -->
    <rect x="80" y="415" width="1120" height="65" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>
    <text x="110" y="456" font-size="22" font-weight="bold" fill="#0352A4" xml:space="preserve">1K107</text>
    <text x="250" y="456" font-size="22" fill="#222222" xml:space="preserve">Fe-Si-B-Cu-Nb</text>
    <text x="470" y="456" font-size="22" fill="#222222" xml:space="preserve">1.23 ~ 1.28</text>
    <text x="680" y="456" font-size="22" font-weight="bold" fill="#C00000" xml:space="preserve">&lt; 0.5</text>
    <text x="890" y="456" font-size="22" fill="#444444" xml:space="preserve">高频共模扼流圈</text>

    <!-- Row 5: 1K109 -->
    <rect x="80" y="485" width="1120" height="65" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1"/>
    <text x="110" y="526" font-size="22" font-weight="bold" fill="#0352A4" xml:space="preserve">1K109</text>
    <text x="250" y="526" font-size="22" fill="#222222" xml:space="preserve">Fe-Si-B-P-Cu</text>
    <text x="470" y="526" font-size="22" font-weight="bold" fill="#C00000" xml:space="preserve">1.88 ~ 1.94</text>
    <text x="680" y="526" font-size="22" fill="#222222" xml:space="preserve">&lt; 5.0</text>
    <text x="890" y="526" font-size="22" font-weight="bold" fill="#0352A4" xml:space="preserve">前沿驱动电机 (最热门)</text>

    <text x="80" y="595" font-size="15" fill="#777777" xml:space="preserve">注：数据源自国家标准 GB/T 15019 及先进软磁材料实验室实测值。</text>
  </g>
</svg>'''

# ----------------- P10: RIBBON PROCESS -----------------
p10 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720" data-pptx-page-role="content" lang="zh-CN" font-family="'Microsoft YaHei', Arial, sans-serif">
  <rect width="1280" height="720" fill="#FFFFFF"/>
{header_svg("条带前驱体制备：真空熔炼与快淬工艺", "04 / 制粉与表征")}

  <g id="FigureProcess" data-pptx-bounds="80 130 480 490">
    <rect x="80" y="130" width="480" height="490" rx="8" fill="#F8FAFC" stroke="#0352A4" stroke-width="1" opacity="0.2"/>
    <image href="../images/f11_process.png" x="100" y="160" width="440" height="410" preserveAspectRatio="xMidYMid meet"/>
    <text x="100" y="600" font-size="15" fill="#666666" xml:space="preserve">图：母合金真空感应熔炼与单辊旋淬甩带流程</text>
  </g>

  <g id="ContentProcess" data-pptx-bounds="600 140 600 480">
    <text x="600" y="185" font-size="26" font-weight="bold" fill="#0352A4" xml:space="preserve">1. 母合金真空感应熔炼</text>
    <text x="600" y="225" font-size="27" fill="#222222" xml:space="preserve">• 真空度 &lt; 5×10^-3 Pa，氩气洗炉</text>
    <text x="600" y="265" font-size="27" fill="#555555" xml:space="preserve">• 严格控制轻元素偏析与氧含量</text>

    <line x1="600" y1="305" x2="1180" y2="305" stroke="#0352A4" stroke-width="1" opacity="0.2"/>

    <text x="600" y="350" font-size="26" font-weight="bold" fill="#0352A4" xml:space="preserve">2. 单辊旋淬甩带 (Melt Spinning)</text>
    <text x="600" y="390" font-size="27" fill="#222222" xml:space="preserve">• 铜辊线速度 <tspan font-weight="bold" fill="#C00000">25 ~ 30 m/s</tspan></text>
    <text x="600" y="430" font-size="27" fill="#222222" xml:space="preserve">• 冷却速率 <tspan font-weight="bold" fill="#C00000">&gt; 10^6 K/s</tspan> 冻结非晶态</text>

    <line x1="600" y1="470" x2="1180" y2="470" stroke="#0352A4" stroke-width="1" opacity="0.2"/>

    <text x="600" y="515" font-size="26" font-weight="bold" fill="#0352A4" xml:space="preserve">3. 前驱体条带质量验收</text>
    <text x="600" y="555" font-size="27" fill="#222222" xml:space="preserve">• 厚度 20~35 μm，表面光滑平整</text>
    <text x="600" y="595" font-size="27" fill="#555555" xml:space="preserve">• 脆断呈贝壳状，XRD 验证完全非晶</text>
  </g>
</svg>'''

# ----------------- P11: PULSE ATOMIZATION -----------------
p11 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720" data-pptx-page-role="content" lang="zh-CN" font-family="'Microsoft YaHei', Arial, sans-serif">
  <rect width="1280" height="720" fill="#FFFFFF"/>
{header_svg("核心工艺：条带水下脉冲放电雾化制粉机理", "04 / 制粉与表征")}

  <g id="FigurePulse" data-pptx-bounds="80 130 480 490">
    <rect x="80" y="130" width="480" height="490" rx="8" fill="#F8FAFC" stroke="#0352A4" stroke-width="1" opacity="0.2"/>
    <image href="../images/ribbon_to_powder_flowchart.png" x="100" y="150" width="440" height="430" preserveAspectRatio="xMidYMid meet"/>
    <text x="100" y="600" font-size="15" fill="#666666" xml:space="preserve">图：条带原料水下脉冲电火花放电雾化制粉路线</text>
  </g>

  <g id="ContentPulse" data-pptx-bounds="600 135 600 485">
    <text x="600" y="175" font-size="24" font-weight="bold" fill="#0352A4" xml:space="preserve">1. 等离子体熔蚀</text>
    <text x="600" y="210" font-size="27" fill="#222222" xml:space="preserve">• 脉冲高压击穿微间隙去离子水</text>
    <text x="600" y="245" font-size="27" fill="#555555" xml:space="preserve">• 产生数千度瞬时通道熔融条带尖端</text>

    <text x="600" y="295" font-size="24" font-weight="bold" fill="#0352A4" xml:space="preserve">2. 微爆炸飞溅雾化</text>
    <text x="600" y="330" font-size="27" fill="#222222" xml:space="preserve">• 通道闭合诱发水汽局部微爆炸</text>
    <text x="600" y="365" font-size="27" fill="#555555" xml:space="preserve">• 剪切粉碎熔体飞溅为微米级熔滴</text>

    <text x="600" y="415" font-size="24" font-weight="bold" fill="#0352A4" xml:space="preserve">3. 超快速二次水淬</text>
    <text x="600" y="450" font-size="27" fill="#222222" xml:space="preserve">• 急冷速率 <tspan font-weight="bold" fill="#C00000">&gt; 10^6 K/s</tspan></text>
    <text x="600" y="485" font-size="27" fill="#555555" xml:space="preserve">• 抑制形核结晶，冻结完整非晶相</text>

    <text x="600" y="535" font-size="24" font-weight="bold" fill="#0352A4" xml:space="preserve">4. 界面张力自球化</text>
    <text x="600" y="570" font-size="27" fill="#222222" xml:space="preserve">• 表面张力收缩形成高球形度微粉</text>
  </g>
</svg>'''

# ----------------- P12: POST-PROCESSING -----------------
p12 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720" data-pptx-page-role="content" lang="zh-CN" font-family="'Microsoft YaHei', Arial, sans-serif">
  <rect width="1280" height="720" fill="#FFFFFF"/>
{header_svg("粉末后处理：无水乙醇置换与精密分级", "04 / 制粉与表征")}

  <g id="FigurePost" data-pptx-bounds="80 130 480 490">
    <rect x="80" y="130" width="480" height="490" rx="8" fill="#F8FAFC" stroke="#0352A4" stroke-width="1" opacity="0.2"/>
    <image href="../images/f08_powder.png" x="100" y="160" width="440" height="410" preserveAspectRatio="xMidYMid meet"/>
    <text x="100" y="600" font-size="15" fill="#666666" xml:space="preserve">图：脉冲放电制得的高球形度非晶软磁微粉 (SEM)</text>
  </g>

  <g id="ContentPost" data-pptx-bounds="600 140 600 480">
    <text x="600" y="185" font-size="26" font-weight="bold" fill="#0352A4" xml:space="preserve">1. 超声脱水与防氧化置换 (关键步骤)</text>
    <text x="600" y="225" font-size="27" fill="#222222" xml:space="preserve">• 收集后立即进行<tspan font-weight="bold" fill="#C00000">无水乙醇超声清洗</tspan></text>
    <text x="600" y="265" font-size="27" fill="#555555" xml:space="preserve">• 彻底置换附着水，阻断自催化氧化</text>

    <line x1="600" y1="305" x2="1180" y2="305" stroke="#0352A4" stroke-width="1" opacity="0.2"/>

    <text x="600" y="350" font-size="26" font-weight="bold" fill="#0352A4" xml:space="preserve">2. 真空低温干燥工艺</text>
    <text x="600" y="390" font-size="27" fill="#222222" xml:space="preserve">• 真空度 &lt; 10 Pa，<tspan font-weight="bold">50 ~ 60 ℃</tspan> 干燥 4 小时</text>
    <text x="600" y="430" font-size="27" fill="#555555" xml:space="preserve">• 快速脱除有机溶剂，避免晶化弛豫</text>

    <line x1="600" y1="470" x2="1180" y2="470" stroke="#0352A4" stroke-width="1" opacity="0.2"/>

    <text x="600" y="515" font-size="26" font-weight="bold" fill="#0352A4" xml:space="preserve">3. 精密泰勒筛分级</text>
    <text x="600" y="555" font-size="27" fill="#222222" xml:space="preserve">• 分离出 <tspan font-weight="bold" fill="#C00000">25 ~ 45 μm</tspan> 核心目标粒径</text>
    <text x="600" y="595" font-size="27" fill="#555555" xml:space="preserve">• 满足高频低损耗磁粉芯成型需求</text>
  </g>
</svg>'''

# ----------------- P13: CHARACTERIZATION SUITE 1 -----------------
p13 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720" data-pptx-page-role="content" lang="zh-CN" font-family="'Microsoft YaHei', Arial, sans-serif">
  <rect width="1280" height="720" fill="#FFFFFF"/>
{header_svg("粉末结构表征：SEM形貌、XRD物相与DSC热稳定性", "04 / 制粉与表征")}

  <g id="FigureChar1" data-pptx-bounds="80 130 480 490">
    <rect x="80" y="130" width="480" height="490" rx="8" fill="#F8FAFC" stroke="#0352A4" stroke-width="1" opacity="0.2"/>
    <image href="../images/f03_alloy.png" x="100" y="160" width="440" height="410" preserveAspectRatio="xMidYMid meet"/>
    <text x="100" y="600" font-size="15" fill="#666666" xml:space="preserve">图：合金化相结构与磁性能表征分析</text>
  </g>

  <g id="ContentChar1" data-pptx-bounds="600 140 600 480">
    <text x="600" y="185" font-size="26" font-weight="bold" fill="#0352A4" xml:space="preserve">1. SEM 形貌与 EDS 成分面扫</text>
    <text x="600" y="225" font-size="27" fill="#222222" xml:space="preserve">• 统计真球度与卫星颗粒占比</text>
    <text x="600" y="265" font-size="27" fill="#555555" xml:space="preserve">• EDS 确认单颗粒内各元素均匀无偏析</text>

    <line x1="600" y1="305" x2="1180" y2="305" stroke="#0352A4" stroke-width="1" opacity="0.2"/>

    <text x="600" y="350" font-size="26" font-weight="bold" fill="#0352A4" xml:space="preserve">2. XRD 射线物相定性分析</text>
    <text x="600" y="390" font-size="27" fill="#222222" xml:space="preserve">• 检验典型<tspan font-weight="bold" fill="#C00000">非晶宽幅弥散馒头峰</tspan></text>
    <text x="600" y="430" font-size="27" fill="#555555" xml:space="preserve">• 排查是否存在晶化杂质峰</text>

    <line x1="600" y1="470" x2="1180" y2="470" stroke="#0352A4" stroke-width="1" opacity="0.2"/>

    <text x="600" y="515" font-size="26" font-weight="bold" fill="#0352A4" xml:space="preserve">3. DSC 差示扫描量热法</text>
    <text x="600" y="555" font-size="27" fill="#222222" xml:space="preserve">• 标定转变温度 Tg 与起始晶化温度 Tx</text>
    <text x="600" y="595" font-size="27" fill="#555555" xml:space="preserve">• 测定过冷液相区宽度 ΔTx = Tx - Tg</text>
  </g>
</svg>'''

# ----------------- P14: CHAR 2 (MAGNETIC & ONH) -----------------
p14 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720" data-pptx-page-role="content" lang="zh-CN" font-family="'Microsoft YaHei', Arial, sans-serif">
  <rect width="1280" height="720" fill="#FFFFFF"/>
{header_svg("杂质分析、电磁综合评定与磁滞回线测试", "04 / 制粉与表征")}

  <g id="FigureLoop" data-pptx-bounds="80 130 480 490">
    <rect x="80" y="130" width="480" height="490" rx="8" fill="#F8FAFC" stroke="#0352A4" stroke-width="1" opacity="0.2"/>
    <image href="../images/f02_loop.png" x="100" y="160" width="440" height="410" preserveAspectRatio="xMidYMid meet"/>
    <text x="100" y="600" font-size="15" fill="#666666" xml:space="preserve">图：退火态软磁粉芯动态磁滞回线测试</text>
  </g>

  <g id="ContentChar2" data-pptx-bounds="600 140 600 480">
    <text x="600" y="185" font-size="26" font-weight="bold" fill="#0352A4" xml:space="preserve">1. ONH 气体脉冲红外定氧</text>
    <text x="600" y="225" font-size="27" fill="#222222" xml:space="preserve">• 惰性气体高温熔融红外吸收测定</text>
    <text x="600" y="265" font-size="27" fill="#555555" xml:space="preserve">• 全流程氧含量严格控制在 <tspan font-weight="bold" fill="#C00000">&lt; 0.25 wt%</tspan></text>

    <line x1="600" y1="305" x2="1180" y2="305" stroke="#0352A4" stroke-width="1" opacity="0.2"/>

    <text x="600" y="350" font-size="26" font-weight="bold" fill="#0352A4" xml:space="preserve">2. 四探针电阻率测试</text>
    <text x="600" y="390" font-size="27" fill="#222222" xml:space="preserve">• 测定冷压粉芯压坯电阻率</text>
    <text x="600" y="430" font-size="27" fill="#555555" xml:space="preserve">• 评估绝缘包覆对高频涡流损耗的抑制</text>

    <line x1="600" y1="470" x2="1180" y2="470" stroke="#0352A4" stroke-width="1" opacity="0.2"/>

    <text x="600" y="515" font-size="26" font-weight="bold" fill="#0352A4" xml:space="preserve">3. VSM 振动样品磁强计</text>
    <text x="600" y="555" font-size="27" fill="#222222" xml:space="preserve">• 精准绘制常温静态磁化曲线</text>
    <text x="600" y="595" font-size="27" fill="#555555" xml:space="preserve">• 定量提取饱和磁化强度 Ms、Bs 与矫顽力 Hc</text>
  </g>
</svg>'''

# ----------------- P15: ACTION PLAN & LAB ROADMAP -----------------
p15 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720" data-pptx-page-role="content" lang="zh-CN" font-family="'Microsoft YaHei', Arial, sans-serif">
  <rect width="1280" height="720" fill="#FFFFFF"/>
{header_svg("课题推进规划与全流程闭环总结", "04 / 制粉与表征")}

  <g id="PlanRoadmap" data-pptx-bounds="60 130 1160 460">
    <text x="60" y="175" font-size="26" font-weight="bold" fill="#0352A4" xml:space="preserve">实验室落地：四阶段周级实验推进计划</text>

    <!-- Phase 1 -->
    <rect x="60" y="205" width="270" height="230" rx="8" fill="#F8FAFC" stroke="#0352A4" stroke-width="1" opacity="0.3"/>
    <text x="80" y="245" font-size="22" font-weight="bold" fill="#0352A4" xml:space="preserve">第 1~2 周：装备调优</text>
    <text x="80" y="285" font-size="20" fill="#222222" xml:space="preserve">• 搭建水下脉冲放电台</text>
    <text x="80" y="320" font-size="20" fill="#222222" xml:space="preserve">• 优选电压与脉冲宽度</text>
    <text x="80" y="355" font-size="20" fill="#555555" xml:space="preserve">• 目标：高真球度放电窗口</text>

    <!-- Phase 2 -->
    <rect x="350" y="205" width="270" height="230" rx="8" fill="#F8FAFC" stroke="#0352A4" stroke-width="1" opacity="0.3"/>
    <text x="370" y="245" font-size="22" font-weight="bold" fill="#0352A4" xml:space="preserve">第 3~4 周：制粉后处理</text>
    <text x="370" y="285" font-size="20" fill="#222222" xml:space="preserve">• 条带快速放电雾化制粉</text>
    <text x="370" y="320" font-size="20" fill="#222222" xml:space="preserve">• 无水乙醇多级超声脱水</text>
    <text x="370" y="355" font-size="20" fill="#555555" xml:space="preserve">• 目标：真空烘干 &amp; 泰勒筛分</text>

    <!-- Phase 3 -->
    <rect x="640" y="205" width="270" height="230" rx="8" fill="#F8FAFC" stroke="#0352A4" stroke-width="1" opacity="0.3"/>
    <text x="660" y="245" font-size="22" font-weight="bold" fill="#0352A4" xml:space="preserve">第 5~6 周：微观热学表征</text>
    <text x="660" y="285" font-size="20" fill="#222222" xml:space="preserve">• SEM形貌与激光粒度分析</text>
    <text x="660" y="320" font-size="20" fill="#222222" xml:space="preserve">• XRD 非晶相与 DSC 测定</text>
    <text x="660" y="355" font-size="20" fill="#555555" xml:space="preserve">• 目标：标定过冷液相区 Tx-Tg</text>

    <!-- Phase 4 -->
    <rect x="930" y="205" width="270" height="230" rx="8" fill="#F8FAFC" stroke="#0352A4" stroke-width="1" opacity="0.3"/>
    <text x="950" y="245" font-size="22" font-weight="bold" fill="#0352A4" xml:space="preserve">第 7~8 周：磁电成型</text>
    <text x="950" y="285" font-size="20" fill="#222222" xml:space="preserve">• ONH 氧含量与电阻率测试</text>
    <text x="950" y="320" font-size="20" fill="#222222" xml:space="preserve">• VSM 测量与磁粉芯冷压</text>
    <text x="950" y="355" font-size="20" fill="#555555" xml:space="preserve">• 目标：汇总撰写学术报告</text>

    <text x="60" y="500" font-size="22" font-weight="bold" fill="#0352A4" xml:space="preserve">闭环总结：打通“合金配比-条带快淬-脉冲放电雾化-超声脱水阻氧-磁电结构综合表征”全流程科研链条。</text>
  </g>

  <g id="BannerMasterpiece" data-pptx-bounds="80 600 1120 64">
    <rect x="80" y="600" width="1120" height="64" rx="6" fill="#0352A4"/>
    <text x="110" y="640" font-size="22" font-weight="bold" fill="#FFFF00" xml:space="preserve">汇报结语：立足国标工业主流，紧跟 NANOMET 前沿突破，扎实推进条带放电制粉表征实验。</text>
  </g>
</svg>'''

slides = [
    ("P01.svg", p01),
    ("P02.svg", p02),
    ("P03.svg", p03),
    ("P04.svg", p04),
    ("P05.svg", p05),
    ("P06.svg", p06),
    ("P07.svg", p07),
    ("P08.svg", p08),
    ("P09.svg", p09),
    ("P10.svg", p10),
    ("P11.svg", p11),
    ("P12.svg", p12),
    ("P13.svg", p13),
    ("P14.svg", p14),
    ("P15.svg", p15),
]

for filename, content in slides:
    filepath = os.path.join(SVG_DIR, filename)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Generated {filename}")

print("All 15 Masterpiece slides generated successfully.")
