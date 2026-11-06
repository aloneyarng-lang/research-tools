"""
Deck D1 Slide Definitions: 铁基软磁合金成分体系横向对比与选型决策候选 (11 Slides)
All font sizes strictly adhere to:
- Title: 28-30 pt bold
- Subtitle / section tag: 18 pt bold
- Body text & table cells: >= 20 pt
- Key labels / badges: >= 18-20 pt
- Top-right: BUAA logo embedded base64
"""

def get_d1_slides(logo_b64):
    slides = []

    # Slide D1-01: 封面与总览结论页
    s1_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <rect width="1280" height="720" fill="#FFFFFF"/>
  <rect x="0" y="0" width="1280" height="8" fill="#0352A4"/>
  <image href="data:image/png;base64,{logo_b64}" x="1030" y="24" width="190" height="42" preserveAspectRatio="xMidYMid meet"/>
  
  <text x="60" y="65" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">候选池批次D · 体系比较第一稿 (D1)</text>
  <text x="60" y="118" font-size="30" font-weight="bold" fill="#0F172A" font-family="Microsoft YaHei, Arial">铁基软磁合金成分体系横向对比与选型决策</text>
  <text x="60" y="156" font-size="20" fill="#475569" font-family="Microsoft YaHei, Arial">面向水介质条带放电制粉课题的成分特性、同工况实测与毕设选型推荐</text>
  <line x1="60" y1="175" x2="1220" y2="175" stroke="#CBD5E1" stroke-width="1.5"/>

  <!-- 3张核心结论卡片 -->
  <!-- 卡片1: 基线推荐 -->
  <g transform="translate(60, 200)">
    <rect width="360" height="450" fill="#F8FAFC" stroke="#0352A4" stroke-width="2" rx="8"/>
    <rect width="360" height="52" fill="#0352A4" rx="8"/>
    <rect y="36" width="360" height="16" fill="#0352A4"/>
    <text x="20" y="34" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">【首选基线】商业 Fe78Si9B13</text>
    <text x="20" y="95" font-size="20" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">■ 工业成熟度与货源完备</text>
    <text x="20" y="130" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">现货成熟商业带材（1K101），宽50 mm、厚30 μm，完全免除实验室自炼熔化与甩带失败风险。</text>
    <text x="20" y="220" font-size="20" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">■ 放电制粉直接证据实测</text>
    <text x="20" y="255" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">Liu2024已验证水介质放电成球性优异（D50 3.9~5.9 μm），同流程压制粉芯损耗低至 59.1 mW/cm³。</text>
    <text x="20" y="345" font-size="20" font-weight="bold" fill="#059669" font-family="Microsoft YaHei, Arial">■ 毕设建议：立足基线做深</text>
    <text x="20" y="380" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">固定成分，聚焦放电能量与表征闭环，实现单一变量严谨归因。</text>
  </g>

  <!-- 卡片2: 科学对照 -->
  <g transform="translate(460, 200)">
    <rect width="360" height="450" fill="#F8FAFC" stroke="#475569" stroke-width="2" rx="8"/>
    <rect width="360" height="52" fill="#334155" rx="8"/>
    <rect y="36" width="360" height="16" fill="#334155"/>
    <text x="20" y="34" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">【严格对照】商业 FeSiBCuNb</text>
    <text x="20" y="95" font-size="20" font-weight="bold" fill="#334155" font-family="Microsoft YaHei, Arial">■ 厘清“前驱体”科学事实</text>
    <text x="20" y="130" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">1K107商业薄带放电所得粉末实测为非晶态，XRD呈弥散宽峰，严禁称为退火纳米晶FINEMET。</text>
    <text x="20" y="220" font-size="20" font-weight="bold" fill="#334155" font-family="Microsoft YaHei, Arial">■ 同工艺损耗略高于基线</text>
    <text x="20" y="255" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">同流程粉芯损耗实测 70.1 mW/cm³，未经优化晶化退火前驱体粉芯并未显现出损耗优势。</text>
    <text x="20" y="345" font-size="20" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">■ 毕设建议：第二阶段对照</text>
    <text x="20" y="380" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">仅在第一阶段基线跑通后，作为放电成球性及物相对比组引入。</text>
  </g>

  <!-- 卡片3: 拓展边界 -->
  <g transform="translate(860, 200)">
    <rect width="360" height="450" fill="#F8FAFC" stroke="#C00000" stroke-width="2" rx="8"/>
    <rect width="360" height="52" fill="#C00000" rx="8"/>
    <rect y="36" width="360" height="16" fill="#C00000"/>
    <text x="20" y="34" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">【拓展边界】高Fe/高P体系</text>
    <text x="20" y="95" font-size="20" font-weight="bold" fill="#C00000" font-family="Microsoft YaHei, Arial">■ 磁性能突破与物理本质</text>
    <text x="20" y="130" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">NANOMET型带材Bs可达1.85~1.87 T，但玻璃形成能力弱，易在急冷中析出粗大初生晶粒。</text>
    <text x="20" y="220" font-size="20" font-weight="bold" fill="#C00000" font-family="Microsoft YaHei, Arial">■ 极窄工艺窗口与设备依赖</text>
    <text x="20" y="255" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">DSC大温差不等于退火窗口；Kubota2011实测退火窗口仅20 ℃，Li2021依赖自制秒级快退火。</text>
    <text x="20" y="345" font-size="20" font-weight="bold" fill="#64748B" font-family="Microsoft YaHei, Arial">■ 毕设建议：列为展望方向</text>
    <text x="20" y="380" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">缺乏水放电证据且无现货商业薄带，本科有限周期内不建议涉及。</text>
  </g>

  <text x="60" y="695" font-size="16" fill="#64748B" font-family="Microsoft YaHei, Arial">来源依据：Liu et al., JMPT 333 (2024) 118610; Kubota et al., JAC 509S (2011); Li et al., Mater. Today 42 (2021) [F001-F015]</text>
</svg>'''
    slides.append(("D1_01_cover", s1_svg, "候选稿D1封面与核心选型决策总览：确立FeSiB首选基线、FeSiBCuNb严谨前驱体对照、高Fe列为拓展边界。"))

    # Slide D1-02: 四大成分体系演进图谱
    s2_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <rect width="1280" height="720" fill="#FFFFFF"/>
  <image href="data:image/png;base64,{logo_b64}" x="1030" y="24" width="190" height="42" preserveAspectRatio="xMidYMid meet"/>
  
  <text x="60" y="45" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">成分体系技术演进</text>
  <text x="60" y="82" font-size="28" font-weight="bold" fill="#0F172A" font-family="Microsoft YaHei, Arial">铁基软磁合金四大典型成分体系的演进脉络与设计逻辑</text>
  <line x1="60" y1="102" x2="1220" y2="102" stroke="#CBD5E1" stroke-width="1.5"/>

  <!-- 4列卡片横向对比 -->
  <!-- 第1列: 传统FeSiB -->
  <g transform="translate(60, 120)">
    <rect width="270" height="530" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" rx="8"/>
    <rect width="270" height="44" fill="#0352A4" rx="8"/>
    <rect y="30" width="270" height="14" fill="#0352A4"/>
    <text x="15" y="29" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">① 传统 Fe-Si-B 非晶</text>
    
    <text x="15" y="75" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">【代表配方与状态】</text>
    <text x="15" y="105" font-size="20" font-weight="bold" fill="#0F172A" font-family="Microsoft YaHei, Arial">Fe78Si9B13 (1K101)</text>
    <text x="15" y="135" font-size="20" fill="#334155" font-family="Microsoft YaHei, Arial">纯非晶薄带 / 非晶粉体</text>

    <text x="15" y="180" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">【核心冶金设计】</text>
    <text x="15" y="210" font-size="20" fill="#334155" font-family="Microsoft YaHei, Arial">类金属元素~22 at.%靠近深共晶点，非晶形成能力极强，临界冷速仅10⁵ K/s。</text>

    <text x="15" y="310" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">【典型性能特征】</text>
    <text x="15" y="340" font-size="20" fill="#334155" font-family="Microsoft YaHei, Arial">Bs = 1.56 T，电阻率高（130 μΩ·cm），放电粉芯损耗 59.1 mW/cm³。</text>

    <text x="15" y="435" font-size="18" font-weight="bold" fill="#C00000" font-family="Microsoft YaHei, Arial">【主要瓶颈限制】</text>
    <text x="15" y="465" font-size="20" fill="#334155" font-family="Microsoft YaHei, Arial">饱和磁感低于硅钢；磁致伸缩系数较大（~27×10⁻⁶）。</text>
  </g>

  <!-- 第2列: FINEMET -->
  <g transform="translate(350, 120)">
    <rect width="270" height="530" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" rx="8"/>
    <rect width="270" height="44" fill="#0284C7" rx="8"/>
    <rect y="30" width="270" height="14" fill="#0284C7"/>
    <text x="15" y="29" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">② Fe-Si-B-Cu-Nb 纳米晶</text>
    
    <text x="15" y="75" font-size="18" font-weight="bold" fill="#0284C7" font-family="Microsoft YaHei, Arial">【代表配方与状态】</text>
    <text x="15" y="105" font-size="20" font-weight="bold" fill="#0F172A" font-family="Microsoft YaHei, Arial">Fe73.5Si13.5B9Cu1Nb3</text>
    <text x="15" y="135" font-size="20" fill="#334155" font-family="Microsoft YaHei, Arial">1K107前驱体 / 晶化带</text>

    <text x="15" y="180" font-size="18" font-weight="bold" fill="#0284C7" font-family="Microsoft YaHei, Arial">【核心冶金设计】</text>
    <text x="15" y="210" font-size="20" fill="#334155" font-family="Microsoft YaHei, Arial">Cu偏聚析出诱导高密度形核，Nb难熔元素拖拽抑制晶粒粗化至约10 nm。</text>

    <text x="15" y="310" font-size="18" font-weight="bold" fill="#0284C7" font-family="Microsoft YaHei, Arial">【典型性能特征】</text>
    <text x="15" y="340" font-size="20" fill="#334155" font-family="Microsoft YaHei, Arial">晶化带材磁导率极高、磁致伸缩近零；未退火放电粉芯损耗 70.1 mW/cm³。</text>

    <text x="15" y="435" font-size="18" font-weight="bold" fill="#C00000" font-family="Microsoft YaHei, Arial">【主要瓶颈限制】</text>
    <text x="15" y="465" font-size="20" fill="#334155" font-family="Microsoft YaHei, Arial">退火后Bs偏低（1.24 T）；前驱体粉末无纳米晶优势。</text>
  </g>

  <!-- 第3列: NANOMET -->
  <g transform="translate(640, 120)">
    <rect width="270" height="530" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" rx="8"/>
    <rect width="270" height="44" fill="#334155" rx="8"/>
    <rect y="30" width="270" height="14" fill="#334155"/>
    <text x="15" y="29" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">③ Fe-Si-B-P-Cu 高Fe</text>
    
    <text x="15" y="75" font-size="18" font-weight="bold" fill="#334155" font-family="Microsoft YaHei, Arial">【代表配方与状态】</text>
    <text x="15" y="105" font-size="20" font-weight="bold" fill="#0F172A" font-family="Microsoft YaHei, Arial">Fe85Si2B8P4Cu1</text>
    <text x="15" y="135" font-size="20" fill="#334155" font-family="Microsoft YaHei, Arial">NANOMET实验纳米晶带</text>

    <text x="15" y="180" font-size="18" font-weight="bold" fill="#334155" font-family="Microsoft YaHei, Arial">【核心冶金设计】</text>
    <text x="15" y="210" font-size="20" fill="#334155" font-family="Microsoft YaHei, Arial">Fe提高至85 at.%，P降低熔点并抑晶，Cu促进形核；带材Bs达1.85 T。</text>

    <text x="15" y="310" font-size="18" font-weight="bold" fill="#334155" font-family="Microsoft YaHei, Arial">【典型性能特征】</text>
    <text x="15" y="340" font-size="20" fill="#334155" font-family="Microsoft YaHei, Arial">Bs = 1.85 T，带材Hc = 6.1 A/m，50 Hz损耗 0.25 W/kg（Kubota2011）。</text>

    <text x="15" y="435" font-size="18" font-weight="bold" fill="#C00000" font-family="Microsoft YaHei, Arial">【主要瓶颈限制】</text>
    <text x="15" y="465" font-size="20" fill="#334155" font-family="Microsoft YaHei, Arial">Hc&lt;10 A/m退火窗口仅20 ℃（445~465 ℃），无商业条带。</text>
  </g>

  <!-- 第4列: 无Cu高Fe -->
  <g transform="translate(930, 120)">
    <rect width="270" height="530" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" rx="8"/>
    <rect width="270" height="44" fill="#64748B" rx="8"/>
    <rect y="30" width="270" height="14" fill="#64748B"/>
    <text x="15" y="29" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">④ Fe-B-Si-P-C 无Cu高Fe</text>
    
    <text x="15" y="75" font-size="18" font-weight="bold" fill="#64748B" font-family="Microsoft YaHei, Arial">【代表配方与状态】</text>
    <text x="15" y="105" font-size="20" font-weight="bold" fill="#0F172A" font-family="Microsoft YaHei, Arial">Fe85.5B10Si2P2C0.5</text>
    <text x="15" y="135" font-size="20" fill="#334155" font-family="Microsoft YaHei, Arial">快退火高磁感纳米晶带</text>

    <text x="15" y="180" font-size="18" font-weight="bold" fill="#64748B" font-family="Microsoft YaHei, Arial">【核心冶金设计】</text>
    <text x="15" y="210" font-size="20" fill="#334155" font-family="Microsoft YaHei, Arial">完全剔除Cu/Nb，利用超快升温速率接触式快退火实现爆轰式均质形核。</text>

    <text x="15" y="310" font-size="18" font-weight="bold" fill="#64748B" font-family="Microsoft YaHei, Arial">【典型性能特征】</text>
    <text x="15" y="340" font-size="20" fill="#334155" font-family="Microsoft YaHei, Arial">Bs = 1.87 T，ΔTx = 143 ℃，470~520 ℃宽区间Hc~12 A/m（Li2021）。</text>

    <text x="15" y="435" font-size="18" font-weight="bold" fill="#C00000" font-family="Microsoft YaHei, Arial">【主要瓶颈限制】</text>
    <text x="15" y="465" font-size="20" fill="#334155" font-family="Microsoft YaHei, Arial">高度依赖特种秒级快退火设备，未见水中条带放电制粉验证。</text>
  </g>
</svg>'''
    slides.append(("D1_02_evolution", s2_svg, "铁基软磁合金四大典型成分体系技术演进与设计逻辑横向对比：传统FeSiB、FINEMET纳米晶、高Fe含Cu与高Fe无Cu快退火。"))

    # Slide D1-03: 水介质条带放电制粉直接对照
    s3_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <rect width="1280" height="720" fill="#FFFFFF"/>
  <image href="data:image/png;base64,{logo_b64}" x="1030" y="24" width="190" height="42" preserveAspectRatio="xMidYMid meet"/>
  
  <text x="60" y="45" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">直接文献证据核验 · Liu2024 JMPT</text>
  <text x="60" y="82" font-size="28" font-weight="bold" fill="#0F172A" font-family="Microsoft YaHei, Arial">水介质条带放电制粉同工况直接实测：FeSiB vs FeSiBCuNb</text>
  <line x1="60" y1="102" x2="1220" y2="102" stroke="#CBD5E1" stroke-width="1.5"/>

  <!-- 左半区: 放电参数与粒径响应表 -->
  <g transform="translate(60, 120)">
    <rect width="560" height="530" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" rx="8"/>
    <text x="24" y="38" font-size="20" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">■ 单脉冲放电能量与粉末粒径实测响应 (FeSiB)</text>
    <text x="24" y="70" font-size="20" fill="#475569" font-family="Microsoft YaHei, Arial">实验条件：条带正极+旋转石墨负极，去离子水介质，20 V / 6 μs脉宽</text>
    
    <!-- 表格：正文表格必须>=20pt -->
    <g transform="translate(24, 90)">
      <rect width="512" height="42" fill="#0352A4" rx="4"/>
      <text x="16" y="28" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">单脉冲能量</text>
      <text x="146" y="28" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">放电电流</text>
      <text x="266" y="28" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">中位径 D50</text>
      <text x="396" y="28" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">特征径 D99</text>
      
      <!-- 行1 -->
      <rect y="46" width="512" height="42" fill="#FFFFFF" stroke="#E2E8F0"/>
      <text x="16" y="74" font-size="20" fill="#0F172A" font-family="Microsoft YaHei, Arial">1.08 mJ</text>
      <text x="146" y="74" font-size="20" fill="#0F172A" font-family="Microsoft YaHei, Arial">9.0 A</text>
      <text x="266" y="74" font-size="20" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">3.9 μm</text>
      <text x="396" y="74" font-size="20" fill="#475569" font-family="Microsoft YaHei, Arial">12.5 μm</text>

      <!-- 行2 -->
      <rect y="92" width="512" height="42" fill="#F1F5F9" stroke="#E2E8F0"/>
      <text x="16" y="120" font-size="20" fill="#0F172A" font-family="Microsoft YaHei, Arial">1.56 mJ</text>
      <text x="146" y="120" font-size="20" fill="#0F172A" font-family="Microsoft YaHei, Arial">13.0 A</text>
      <text x="266" y="120" font-size="20" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">4.5 μm</text>
      <text x="396" y="120" font-size="20" fill="#475569" font-family="Microsoft YaHei, Arial">14.3 μm</text>

      <!-- 行3 -->
      <rect y="138" width="512" height="42" fill="#FFFFFF" stroke="#E2E8F0"/>
      <text x="16" y="166" font-size="20" fill="#0F172A" font-family="Microsoft YaHei, Arial">1.98 mJ</text>
      <text x="146" y="166" font-size="20" fill="#0F172A" font-family="Microsoft YaHei, Arial">16.5 A</text>
      <text x="266" y="166" font-size="20" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">5.0 μm</text>
      <text x="396" y="166" font-size="20" fill="#475569" font-family="Microsoft YaHei, Arial">15.8 μm</text>

      <!-- 行4 -->
      <rect y="184" width="512" height="42" fill="#F1F5F9" stroke="#E2E8F0"/>
      <text x="16" y="212" font-size="20" fill="#0F172A" font-family="Microsoft YaHei, Arial">2.52 mJ</text>
      <text x="146" y="212" font-size="20" fill="#0F172A" font-family="Microsoft YaHei, Arial">21.0 A</text>
      <text x="266" y="212" font-size="20" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">5.9 μm</text>
      <text x="396" y="212" font-size="20" fill="#475569" font-family="Microsoft YaHei, Arial">17.7 μm</text>
    </g>

    <text x="24" y="360" font-size="20" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">【规律总结】</text>
    <text x="24" y="395" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">1. 放电能量从1.08增至2.52 mJ，熔池体积增加，中位径由3.9平稳增至5.9 μm。</text>
    <text x="24" y="440" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">2. 全能量范围内D99均控制在18 μm以下，呈现超细球形微粉分布特性。</text>
    <text x="24" y="485" font-size="20" fill="#C00000" font-family="Microsoft YaHei, Arial">3. 严正声明：文献工况基于积分波形，不可直接等同于70 V电源峰值设定。</text>
  </g>

  <!-- 右半区: 物相结构与磁性实测事实 -->
  <g transform="translate(660, 120)">
    <rect width="560" height="530" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" rx="8"/>
    <text x="24" y="38" font-size="20" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">■ 放电粉末微观组织与磁性能实测证据</text>
    
    <g transform="translate(24, 65)">
      <rect width="512" height="130" fill="#FFFFFF" stroke="#CBD5E1" rx="6"/>
      <text x="16" y="32" font-size="20" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">1. XRD 确证两者保持非晶态 [F005]</text>
      <text x="16" y="65" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">在2.52 mJ工况下，FeSiB 与 FeSiBCuNb 放电粉末 XRD 谱图均呈现典型非晶弥散馒头峰，水淬冷速完全抑制了结晶化。</text>
      <text x="16" y="105" font-size="20" font-weight="bold" fill="#C00000" font-family="Microsoft YaHei, Arial">核心事实：放电态FeSiBCuNb为非晶粉末，绝非纳米晶！</text>
    </g>

    <g transform="translate(24, 215)">
      <rect width="512" height="130" fill="#FFFFFF" stroke="#CBD5E1" rx="6"/>
      <text x="16" y="32" font-size="20" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">2. 室温饱和磁化强度 Ms 高度守恒 [F005]</text>
      <text x="16" y="65" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">在室温 ±20 kOe 外加磁场下测量，放电粉末的磁滞回线与原始薄带母材重合，Ms 基本相同，证明放电未造成主体相磁性劣化。</text>
    </g>

    <g transform="translate(24, 365)">
      <rect width="512" height="145" fill="#FFFFFF" stroke="#CBD5E1" rx="6"/>
      <text x="16" y="32" font-size="20" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">3. 表面原位纳米富氧绝缘层 [F004]</text>
      <text x="16" y="65" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">AES深度剖析显示典型约9~10 μm颗粒表层存在约 40 nm 富氧绝缘层；TEM/SAED确证表层与内部均为非晶。</text>
      <text x="16" y="115" font-size="20" fill="#64748B" font-family="Microsoft YaHei, Arial">注：40 nm为单颗粒证据，XRD未见晶相氧化物峰≠无氧化层。</text>
    </g>
  </g>
</svg>'''
    slides.append(("D1_03_discharge_evidence", s3_svg, "水介质条带放电制粉直接对照：Liu2024 JMPT能量与粒径数据表、XRD保持非晶确证及40nm富氧层实测。"))

    # Slide D1-04: 压制非晶粉芯同工艺损耗实测
    s4_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <rect width="1280" height="720" fill="#FFFFFF"/>
  <image href="data:image/png;base64,{logo_b64}" x="1030" y="24" width="190" height="42" preserveAspectRatio="xMidYMid meet"/>
  
  <text x="60" y="45" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">粉芯损耗同工艺实测剖析</text>
  <text x="60" y="82" font-size="28" font-weight="bold" fill="#0F172A" font-family="Microsoft YaHei, Arial">压制非晶粉芯同工艺损耗实测：澄清“前驱体”与“致密纳米晶”</text>
  <line x1="60" y1="102" x2="1220" y2="102" stroke="#CBD5E1" stroke-width="1.5"/>

  <!-- 顶部工艺横幅 -->
  <g transform="translate(60, 115)">
    <rect width="1160" height="55" fill="#EFF6FF" stroke="#0352A4" stroke-width="1.5" rx="6"/>
    <text x="20" y="35" font-size="20" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">【同流程基准】文献严格统一工艺条件 [F006]：</text>
    <text x="440" y="35" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">99 wt.%放电粉末 + 1 wt.%酚醛树脂，800 MPa冷压，N2保护 423 K 1h + 673 K 1h退火</text>
  </g>

  <!-- 3列数据卡片 -->
  <!-- 卡片1: FeSiB -->
  <g transform="translate(60, 190)">
    <rect width="360" height="380" fill="#F8FAFC" stroke="#0352A4" stroke-width="2" rx="8"/>
    <rect width="360" height="48" fill="#0352A4" rx="8"/>
    <rect y="32" width="360" height="16" fill="#0352A4"/>
    <text x="20" y="32" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">FeSiB-SS (非晶粉芯)</text>
    
    <text x="20" y="85" font-size="18" fill="#64748B" font-family="Microsoft YaHei, Arial">体积损耗 Pcv (100 kHz, 50 mT)</text>
    <text x="20" y="130" font-size="32" font-weight="bold" fill="#0352A4" font-family="Arial">59.1 <tspan font-size="20" font-weight="normal" fill="#64748B">mW/cm³</tspan></text>
    
    <line x1="20" y1="155" x2="340" y2="155" stroke="#CBD5E1" stroke-width="1"/>

    <text x="20" y="190" font-size="18" fill="#64748B" font-family="Microsoft YaHei, Arial">1 kHz 有效磁导率 μe</text>
    <text x="20" y="235" font-size="30" font-weight="bold" fill="#0F172A" font-family="Arial">28.2</text>
    
    <text x="20" y="285" font-size="20" font-weight="bold" fill="#059669" font-family="Microsoft YaHei, Arial">■ 性能表现最优：</text>
    <text x="20" y="320" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">保持纯非晶态高电阻率，表面40 nm氧化层协同树脂提供有效层间绝缘。</text>
  </g>

  <!-- 卡片2: FeSiBCuNb -->
  <g transform="translate(460, 190)">
    <rect width="360" height="380" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="2" rx="8"/>
    <rect width="360" height="48" fill="#334155" rx="8"/>
    <rect y="32" width="360" height="16" fill="#334155"/>
    <text x="20" y="32" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">FeSiBCuNb-SS (非晶前驱体)</text>
    
    <text x="20" y="85" font-size="18" fill="#64748B" font-family="Microsoft YaHei, Arial">体积损耗 Pcv (100 kHz, 50 mT)</text>
    <text x="20" y="130" font-size="32" font-weight="bold" fill="#C00000" font-family="Arial">70.1 <tspan font-size="20" font-weight="normal" fill="#64748B">mW/cm³</tspan></text>
    
    <line x1="20" y1="155" x2="340" y2="155" stroke="#CBD5E1" stroke-width="1"/>

    <text x="20" y="190" font-size="18" fill="#64748B" font-family="Microsoft YaHei, Arial">1 kHz 有效磁导率 μe</text>
    <text x="20" y="235" font-size="30" font-weight="bold" fill="#0F172A" font-family="Arial">28.5</text>
    
    <text x="20" y="285" font-size="20" font-weight="bold" fill="#C00000" font-family="Microsoft YaHei, Arial">■ 损耗高出 18.6%：</text>
    <text x="20" y="320" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">未退火晶化前驱体粉末无纳米晶优势，反而引入微观成分偏聚导致损耗上升。</text>
  </g>

  <!-- 卡片3: FeSi 对照 -->
  <g transform="translate(860, 190)">
    <rect width="360" height="380" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="2" rx="8"/>
    <rect width="360" height="48" fill="#64748B" rx="8"/>
    <rect y="32" width="360" height="16" fill="#64748B"/>
    <text x="20" y="32" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">FeSi-SS (晶态对照)</text>
    
    <text x="20" y="85" font-size="18" fill="#64748B" font-family="Microsoft YaHei, Arial">体积损耗 Pcv (100 kHz, 50 mT)</text>
    <text x="20" y="130" font-size="32" font-weight="bold" fill="#64748B" font-family="Arial">122.6 <tspan font-size="20" font-weight="normal" fill="#64748B">mW/cm³</tspan></text>
    
    <line x1="20" y1="155" x2="340" y2="155" stroke="#CBD5E1" stroke-width="1"/>

    <text x="20" y="190" font-size="18" fill="#64748B" font-family="Microsoft YaHei, Arial">1 kHz 有效磁导率 μe</text>
    <text x="20" y="235" font-size="30" font-weight="bold" fill="#64748B" font-family="Arial">未报告数值</text>
    
    <text x="20" y="285" font-size="20" font-weight="bold" fill="#64748B" font-family="Microsoft YaHei, Arial">■ 损耗超非晶粉芯2倍：</text>
    <text x="20" y="320" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">晶态硅钢电阻率低（~45 μΩ·cm），高频涡流损耗急剧恶化，证实非晶态必要性。</text>
  </g>

  <!-- 底部红线提示 -->
  <g transform="translate(60, 590)">
    <rect width="1160" height="75" fill="#FEF2F2" stroke="#EF4444" stroke-width="1.5" rx="6"/>
    <text x="20" y="32" font-size="20" font-weight="bold" fill="#DC2626" font-family="Microsoft YaHei, Arial">⚠ 严正科学辨析：警惕跨材料状态的虚假排名</text>
    <text x="20" y="62" font-size="20" fill="#991B1B" font-family="Microsoft YaHei, Arial">此组数据仅证明本工艺下FeSiB非晶粉芯优于未晶化的FeSiBCuNb前驱体粉芯；绝对不能外推宣称FeSiB优于已最佳纳米晶化的FINEMET带材！</text>
  </g>
</svg>'''
    slides.append(("D1_04_core_loss", s4_svg, "压制非晶粉芯同工艺损耗实测：FeSiB 59.1 vs FeSiBCuNb 70.1 mW/cm³，澄清非晶前驱体粉末与致密纳米晶的本质差异。"))

    # Slide D1-05: 高Fe高饱和磁感体系特征与工艺边界
    s5_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <rect width="1280" height="720" fill="#FFFFFF"/>
  <image href="data:image/png;base64,{logo_b64}" x="1030" y="24" width="190" height="42" preserveAspectRatio="xMidYMid meet"/>
  
  <text x="60" y="45" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">高Fe路线客观审视</text>
  <text x="60" y="82" font-size="28" font-weight="bold" fill="#0F172A" font-family="Microsoft YaHei, Arial">高饱和磁感(Bs>1.8 T)高Fe合金体系的成分突破与工艺代价</text>
  <line x1="60" y1="102" x2="1220" y2="102" stroke="#CBD5E1" stroke-width="1.5"/>

  <!-- 左右两张大卡片 -->
  <!-- 左卡片: Kubota2011 -->
  <g transform="translate(60, 120)">
    <rect width="560" height="420" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" rx="8"/>
    <rect width="560" height="44" fill="#0352A4" rx="8"/>
    <rect y="30" width="560" height="14" fill="#0352A4"/>
    <text x="20" y="29" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">案例一：Fe85Si2B8P4Cu1 (Kubota2011) [F012-F013]</text>

    <text x="20" y="75" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">【实测磁性能数据】</text>
    <text x="20" y="105" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">饱和磁感 Bs = 1.85 T，矫顽力 Hc = 6.1 A/m (表1 465 ℃/600 s处理)。</text>
    <text x="20" y="135" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">1 kHz有效磁导率 27000，50 Hz/1.5 T铁损仅 0.25 W/kg。</text>

    <line x1="20" y1="160" x2="540" y2="160" stroke="#CBD5E1" stroke-width="1"/>

    <text x="20" y="195" font-size="18" font-weight="bold" fill="#C00000" font-family="Microsoft YaHei, Arial">【工艺窗口真相辨析】</text>
    <text x="20" y="225" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">DSC曲线上两次晶化事件间隔超过 130 ℃（峰间距看似很大）。</text>
    <text x="20" y="260" font-size="20" font-weight="bold" fill="#DC2626" font-family="Microsoft YaHei, Arial">但保持 Hc &lt; 10 A/m 的有效退火窗口仅在 445~465 ℃（仅约20 ℃！）。</text>
    <text x="20" y="295" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">一旦超过470 ℃退火，硬磁化合物相析出，矫顽力急剧劣化飙升。</text>

    <line x1="20" y1="320" x2="540" y2="320" stroke="#CBD5E1" stroke-width="1"/>

    <text x="20" y="355" font-size="18" font-weight="bold" fill="#64748B" font-family="Microsoft YaHei, Arial">【对本毕设的含义】</text>
    <text x="20" y="390" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">此为退火纳米晶带材实测，缺乏水中放电制粉数据；不可套用。</text>
  </g>

  <!-- 右卡片: Li2021 -->
  <g transform="translate(660, 120)">
    <rect width="560" height="420" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" rx="8"/>
    <rect width="560" height="44" fill="#334155" rx="8"/>
    <rect y="30" width="560" height="14" fill="#334155"/>
    <text x="20" y="29" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">案例二：Fe85.5B10Si2P2C0.5 (Li2021) [F014-F015]</text>

    <text x="20" y="75" font-size="18" font-weight="bold" fill="#334155" font-family="Microsoft YaHei, Arial">【实测磁性能数据】</text>
    <text x="20" y="105" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">饱和磁感 Bs = 1.87 T，矫顽力 Hc ~ 12 A/m，平均晶粒约 21 nm。</text>
    <text x="20" y="135" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">成分不含任何贵金属 Cu 或难熔元素 Nb，ΔTx = 143 ℃。</text>

    <line x1="20" y1="160" x2="540" y2="160" stroke="#CBD5E1" stroke-width="1"/>

    <text x="20" y="195" font-size="18" font-weight="bold" fill="#0284C7" font-family="Microsoft YaHei, Arial">【拓宽退火窗口的反例】</text>
    <text x="20" y="225" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">在 470~520 ℃（50 ℃宽窗口）内均可获得良好软磁性。</text>
    <text x="20" y="260" font-size="20" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">关键边界：高度依赖特种接触式快速退火装置（12 s精确控温）。</text>
    <text x="20" y="295" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">该文对比指出：普通管式炉常规退火晶粒粗大，软磁性严重劣化。</text>

    <line x1="20" y1="320" x2="540" y2="320" stroke="#CBD5E1" stroke-width="1"/>

    <text x="20" y="355" font-size="18" font-weight="bold" fill="#64748B" font-family="Microsoft YaHei, Arial">【对本毕设的含义】</text>
    <text x="20" y="390" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">常规实验室缺乏秒级快退火装备，不可假设本课题已具备此条件。</text>
  </g>

  <!-- 底部决策建议条 -->
  <g transform="translate(60, 560)">
    <rect width="1160" height="95" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="1.5" rx="6"/>
    <text x="20" y="35" font-size="20" font-weight="bold" fill="#0F172A" font-family="Microsoft YaHei, Arial">■ 本科毕设选型结论与边界把控：</text>
    <text x="20" y="68" font-size="20" fill="#334155" font-family="Microsoft YaHei, Arial">高Fe体系虽然具备Bs接近甚至匹敌硅钢的巨大优势，但在本课题“水介质条带放电制粉”情境下，缺乏现成商业条带与同工况放电粉芯数据支持。本科毕设应将其作为前沿拓展评述，而非贸然作为第一期实验主选。</text>
  </g>
</svg>'''
    slides.append(("D1_05_high_fe_boundary", s5_svg, "高Fe高饱和磁感体系特征与工艺边界：剖析Kubota2011有效退火窗口仅20℃真相，对比Li2021秒级快退火设备依赖。"))

    # Slide D1-06: 四大成分体系工程与性能综合对比表
    s6_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <rect width="1280" height="720" fill="#FFFFFF"/>
  <image href="data:image/png;base64,{logo_b64}" x="1030" y="24" width="190" height="42" preserveAspectRatio="xMidYMid meet"/>
  
  <text x="60" y="45" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">综合决策矩阵</text>
  <text x="60" y="82" font-size="28" font-weight="bold" fill="#0F172A" font-family="Microsoft YaHei, Arial">四大典型铁基成分体系工程与性能综合矩阵</text>
  <line x1="60" y1="102" x2="1220" y2="102" stroke="#CBD5E1" stroke-width="1.5"/>

  <!-- 表格区域：字号>=20pt，透明可追溯 -->
  <g transform="translate(60, 120)">
    <!-- 表头 -->
    <rect width="1160" height="50" fill="#0352A4" rx="6"/>
    <text x="20" y="33" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">体系分类</text>
    <text x="180" y="33" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">代表配方</text>
    <text x="440" y="33" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">饱和磁感 Bs</text>
    <text x="600" y="33" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">工业条带可得性</text>
    <text x="800" y="33" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">放电制粉实测证据</text>
    <text x="1010" y="33" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">毕设推荐</text>

    <!-- 行1: 传统FeSiB -->
    <rect y="58" width="1160" height="75" fill="#F8FAFC" stroke="#E2E8F0" rx="4"/>
    <text x="20" y="94" font-size="20" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">传统非晶</text>
    <text x="20" y="122" font-size="18" fill="#64748B" font-family="Microsoft YaHei, Arial">Fe-Si-B</text>
    <text x="180" y="94" font-size="20" font-weight="bold" fill="#0F172A" font-family="Arial">Fe78Si9B13</text>
    <text x="180" y="122" font-size="18" fill="#64748B" font-family="Microsoft YaHei, Arial">国标1K101</text>
    <text x="440" y="94" font-size="20" font-weight="bold" fill="#0F172A" font-family="Arial">1.56 T</text>
    <text x="440" y="122" font-size="18" fill="#64748B" font-family="Microsoft YaHei, Arial">非晶带材态</text>
    <text x="600" y="94" font-size="20" font-weight="bold" fill="#059669" font-family="Microsoft YaHei, Arial">极高 (工业现货)</text>
    <text x="600" y="122" font-size="18" fill="#64748B" font-family="Microsoft YaHei, Arial">50 mm宽/30 μm厚</text>
    <text x="800" y="94" font-size="20" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">直接水放电制粉</text>
    <text x="800" y="122" font-size="18" fill="#64748B" font-family="Microsoft YaHei, Arial">损耗 59.1 mW/cm³</text>
    <text x="1010" y="94" font-size="20" font-weight="bold" fill="#059669" font-family="Microsoft YaHei, Arial">★★★★★</text>
    <text x="1010" y="122" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">首选基线</text>

    <!-- 行2: FINEMET -->
    <rect y="140" width="1160" height="75" fill="#FFFFFF" stroke="#E2E8F0" rx="4"/>
    <text x="20" y="176" font-size="20" font-weight="bold" fill="#0284C7" font-family="Microsoft YaHei, Arial">经典纳米晶</text>
    <text x="20" y="204" font-size="18" fill="#64748B" font-family="Microsoft YaHei, Arial">FeSiBCuNb</text>
    <text x="180" y="176" font-size="20" font-weight="bold" fill="#0F172A" font-family="Arial">Fe73.5Si13.5B9Cu1Nb3</text>
    <text x="180" y="204" font-size="18" fill="#64748B" font-family="Microsoft YaHei, Arial">国标1K107前驱</text>
    <text x="440" y="176" font-size="20" font-weight="bold" fill="#0F172A" font-family="Arial">1.24 T</text>
    <text x="440" y="204" font-size="18" fill="#64748B" font-family="Microsoft YaHei, Arial">退火纳米晶带材</text>
    <text x="600" y="176" font-size="20" font-weight="bold" fill="#059669" font-family="Microsoft YaHei, Arial">极高 (工业现货)</text>
    <text x="600" y="204" font-size="18" fill="#64748B" font-family="Microsoft YaHei, Arial">商业非晶前驱带</text>
    <text x="800" y="176" font-size="20" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">直接水放电制粉</text>
    <text x="800" y="204" font-size="18" fill="#64748B" font-family="Microsoft YaHei, Arial">未退火 70.1 mW/cm³</text>
    <text x="1010" y="176" font-size="20" font-weight="bold" fill="#0284C7" font-family="Microsoft YaHei, Arial">★★★★☆</text>
    <text x="1010" y="204" font-size="18" font-weight="bold" fill="#334155" font-family="Microsoft YaHei, Arial">严格对照</text>

    <!-- 行3: 高Fe含Cu -->
    <rect y="222" width="1160" height="75" fill="#F8FAFC" stroke="#E2E8F0" rx="4"/>
    <text x="20" y="258" font-size="20" font-weight="bold" fill="#334155" font-family="Microsoft YaHei, Arial">高Fe含Cu</text>
    <text x="20" y="286" font-size="18" fill="#64748B" font-family="Microsoft YaHei, Arial">Fe-Si-B-P-Cu</text>
    <text x="180" y="258" font-size="20" font-weight="bold" fill="#0F172A" font-family="Arial">Fe85Si2B8P4Cu1</text>
    <text x="180" y="286" font-size="18" fill="#64748B" font-family="Microsoft YaHei, Arial">NANOMET型</text>
    <text x="440" y="258" font-size="20" font-weight="bold" fill="#0F172A" font-family="Arial">1.85 T</text>
    <text x="440" y="286" font-size="18" fill="#64748B" font-family="Microsoft YaHei, Arial">退火纳米晶带材</text>
    <text x="600" y="258" font-size="20" font-weight="bold" fill="#D97706" font-family="Microsoft YaHei, Arial">低 (需定制熔炼)</text>
    <text x="600" y="286" font-size="18" fill="#64748B" font-family="Microsoft YaHei, Arial">无成熟工业带材</text>
    <text x="800" y="258" font-size="20" fill="#64748B" font-family="Microsoft YaHei, Arial">仅煤油铸态棒放电</text>
    <text x="800" y="286" font-size="18" fill="#64748B" font-family="Microsoft YaHei, Arial">无水条带放电数据</text>
    <text x="1010" y="258" font-size="20" font-weight="bold" fill="#D97706" font-family="Microsoft YaHei, Arial">★★☆☆☆</text>
    <text x="1010" y="286" font-size="18" fill="#64748B" font-family="Microsoft YaHei, Arial">条件受限</text>

    <!-- 行4: 高Fe无Cu -->
    <rect y="304" width="1160" height="75" fill="#FFFFFF" stroke="#E2E8F0" rx="4"/>
    <text x="20" y="340" font-size="20" font-weight="bold" fill="#64748B" font-family="Microsoft YaHei, Arial">高Fe无Cu</text>
    <text x="20" y="368" font-size="18" fill="#64748B" font-family="Microsoft YaHei, Arial">Fe-B-Si-P-C</text>
    <text x="180" y="340" font-size="20" font-weight="bold" fill="#0F172A" font-family="Arial">Fe85.5B10Si2P2C0.5</text>
    <text x="180" y="368" font-size="18" fill="#64748B" font-family="Microsoft YaHei, Arial">Li2021快退火</text>
    <text x="440" y="340" font-size="20" font-weight="bold" fill="#0F172A" font-family="Arial">1.87 T</text>
    <text x="440" y="368" font-size="18" fill="#64748B" font-family="Microsoft YaHei, Arial">秒级快退火带材</text>
    <text x="600" y="340" font-size="20" font-weight="bold" fill="#DC2626" font-family="Microsoft YaHei, Arial">极低 (实验室级)</text>
    <text x="600" y="368" font-size="18" fill="#64748B" font-family="Microsoft YaHei, Arial">高真空甩带设备</text>
    <text x="800" y="340" font-size="20" fill="#64748B" font-family="Microsoft YaHei, Arial">未见放电制粉报道</text>
    <text x="800" y="368" font-size="18" fill="#64748B" font-family="Microsoft YaHei, Arial">依赖自制快退火</text>
    <text x="1010" y="340" font-size="20" font-weight="bold" fill="#DC2626" font-family="Microsoft YaHei, Arial">★☆☆☆☆</text>
    <text x="1010" y="368" font-size="18" fill="#64748B" font-family="Microsoft YaHei, Arial">暂不建议</text>
  </g>

  <g transform="translate(60, 520)">
    <rect width="1160" height="130" fill="#EFF6FF" stroke="#0352A4" stroke-width="1.5" rx="6"/>
    <text x="20" y="32" font-size="20" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">■ 毕设工程决策总结：</text>
    <text x="20" y="65" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">1. 饱和磁感Bs与放电可实施性不可混为一谈：带材文献中高Bs需特定冶金甩带及退火条件，非放电粉末天然属性。</text>
    <text x="20" y="100" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">2. 课题最高置信度路线：锁定商业Fe78Si9B13（1K101）为主线，以Fe73.5Si13.5B9Cu1Nb3（1K107）为对照，确保闭环完成。</text>
  </g>
</svg>'''
    slides.append(("D1_06_comprehensive_matrix", s6_svg, "四大典型铁基成分体系工程与性能综合矩阵表：正文字号>=20pt，对比Bs、条带可得性、放电实证与毕设推荐评级。"))

    # Slide D1-07: 从薄带到粉芯相结构演化全景
    s7_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <rect width="1280" height="720" fill="#FFFFFF"/>
  <image href="data:image/png;base64,{logo_b64}" x="1030" y="24" width="190" height="42" preserveAspectRatio="xMidYMid meet"/>
  
  <text x="60" y="45" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">工艺链与物相演变</text>
  <text x="60" y="82" font-size="28" font-weight="bold" fill="#0F172A" font-family="Microsoft YaHei, Arial">从原材料薄带到压制粉芯：相结构演化与性能分期边界</text>
  <line x1="60" y1="102" x2="1220" y2="102" stroke="#CBD5E1" stroke-width="1.5"/>

  <!-- 4阶段流程卡片 -->
  <g transform="translate(60, 120)">
    <rect width="270" height="520" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" rx="8"/>
    <rect width="270" height="44" fill="#0352A4" rx="8"/>
    <rect y="30" width="270" height="14" fill="#0352A4"/>
    <text x="15" y="29" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">阶段一：母材薄带态</text>

    <text x="15" y="75" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">【形态与尺寸】</text>
    <text x="15" y="105" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">单辊快速纺丝连续薄带，宽50 mm、厚约30 μm。</text>

    <text x="15" y="170" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">【相结构状态】</text>
    <text x="15" y="200" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">XRD纯非晶弥散相；甩带骤冷保留极高内应力。</text>

    <text x="15" y="280" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">【磁性能基准】</text>
    <text x="15" y="310" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">FeSiB: Bs~1.56 T</text>
    <text x="15" y="340" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">FeSiBCuNb: 前驱体</text>

    <text x="15" y="420" font-size="18" font-weight="bold" fill="#64748B" font-family="Microsoft YaHei, Arial">【实验角色】</text>
    <text x="15" y="450" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">放电正极材料，成分均一性决定放电稳定性。</text>
  </g>

  <g transform="translate(350, 120)">
    <rect width="270" height="520" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" rx="8"/>
    <rect width="270" height="44" fill="#0284C7" rx="8"/>
    <rect y="30" width="270" height="14" fill="#0284C7"/>
    <text x="15" y="29" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">阶段二：放电粉末态</text>

    <text x="15" y="75" font-size="18" font-weight="bold" fill="#0284C7" font-family="Microsoft YaHei, Arial">【形态与尺寸】</text>
    <text x="15" y="105" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">电火花微熔滴球化，D50 3.9~5.9 μm，高球形度。</text>

    <text x="15" y="170" font-size="18" font-weight="bold" fill="#0284C7" font-family="Microsoft YaHei, Arial">【相结构状态】</text>
    <text x="15" y="200" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">水介质冷速>10⁶ K/s，XRD保持非晶；表层原位生成约40 nm富氧绝缘层。</text>

    <text x="15" y="280" font-size="18" font-weight="bold" fill="#0284C7" font-family="Microsoft YaHei, Arial">【磁性能基准】</text>
    <text x="15" y="310" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">粉末Ms与条带相同；两者均处于非晶态。</text>

    <text x="15" y="420" font-size="18" font-weight="bold" fill="#059669" font-family="Microsoft YaHei, Arial">【毕设核心产出】</text>
    <text x="15" y="450" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">掌握放电参数对粒径与非晶度的调控规律。</text>
  </g>

  <g transform="translate(640, 120)">
    <rect width="270" height="520" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" rx="8"/>
    <rect width="270" height="44" fill="#334155" rx="8"/>
    <rect y="30" width="270" height="14" fill="#334155"/>
    <text x="15" y="29" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">阶段三：成型粉芯态</text>

    <text x="15" y="75" font-size="18" font-weight="bold" fill="#334155" font-family="Microsoft YaHei, Arial">【形态与尺寸】</text>
    <text x="15" y="105" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">1 wt.%树脂，800 MPa压制环形磁芯（OD 9.7 mm）。</text>

    <text x="15" y="170" font-size="18" font-weight="bold" fill="#334155" font-family="Microsoft YaHei, Arial">【相结构状态】</text>
    <text x="15" y="200" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">颗粒被绝缘介质阻隔，引入成型机械应力与微气孔。</text>

    <text x="15" y="280" font-size="18" font-weight="bold" fill="#334155" font-family="Microsoft YaHei, Arial">【磁性能基准】</text>
    <text x="15" y="310" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">有效磁导率 μe 约 28；退火前损耗偏高。</text>

    <text x="15" y="420" font-size="18" font-weight="bold" fill="#64748B" font-family="Microsoft YaHei, Arial">【工程要求】</text>
    <text x="15" y="450" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">需合适模具与压机，颗粒表面绝缘层不可破坏。</text>
  </g>

  <g transform="translate(930, 120)">
    <rect width="270" height="520" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" rx="8"/>
    <rect width="270" height="44" fill="#C00000" rx="8"/>
    <rect y="30" width="270" height="14" fill="#C00000"/>
    <text x="15" y="29" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">阶段四：退火分歧态</text>

    <text x="15" y="75" font-size="18" font-weight="bold" fill="#C00000" font-family="Microsoft YaHei, Arial">【分支A: 去应力非晶】</text>
    <text x="15" y="105" font-size="20" fill="#0352A4" font-family="Microsoft YaHei, Arial">423~673 K 低温退火</text>
    <text x="15" y="135" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">释放机械应力，保持非晶；FeSiB损耗 59.1 mW/cm³。</text>

    <line x1="15" y1="180" x2="255" y2="180" stroke="#CBD5E1" stroke-width="1"/>

    <text x="15" y="215" font-size="18" font-weight="bold" fill="#C00000" font-family="Microsoft YaHei, Arial">【分支B: 纳米晶化退火】</text>
    <text x="15" y="245" font-size="20" fill="#C00000" font-family="Microsoft YaHei, Arial">>780 K 高温晶化</text>
    <text x="15" y="275" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">Cu析出诱导纳米相；树脂若耐温不足将碳化导致绝缘失效。</text>

    <line x1="15" y1="320" x2="255" y2="320" stroke="#CBD5E1" stroke-width="1"/>

    <text x="15" y="355" font-size="18" font-weight="bold" fill="#64748B" font-family="Microsoft YaHei, Arial">【毕设路线建议】</text>
    <text x="15" y="385" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">首选分支A非晶粉芯；高温晶化包覆属拓展课题。</text>
  </g>
</svg>'''
    slides.append(("D1_07_phase_evolution", s7_svg, "从原材料薄带到压制粉芯：四阶段物相结构演化全景与低温去应力vs高温晶化退火分歧。"))

    # Slide D1-08: Cu与难熔元素配比对放电制粉过程的影响
    s8_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <rect width="1280" height="720" fill="#FFFFFF"/>
  <image href="data:image/png;base64,{logo_b64}" x="1030" y="24" width="190" height="42" preserveAspectRatio="xMidYMid meet"/>
  
  <text x="60" y="45" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">微观物理化学过程</text>
  <text x="60" y="82" font-size="28" font-weight="bold" fill="#0F172A" font-family="Microsoft YaHei, Arial">Cu与难熔元素配比对电火花放电蚀除与骤冷凝固的影响</text>
  <line x1="60" y1="102" x2="1220" y2="102" stroke="#CBD5E1" stroke-width="1.5"/>

  <!-- 3大维度卡片 -->
  <g transform="translate(60, 120)">
    <rect width="360" height="530" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" rx="8"/>
    <rect width="360" height="44" fill="#0352A4" rx="8"/>
    <rect y="30" width="360" height="14" fill="#0352A4"/>
    <text x="20" y="29" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">1. 放电通道与电弧稳定性</text>

    <text x="20" y="75" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">【电导率与接触电阻效应】</text>
    <text x="20" y="110" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">铜元素（Cu）具有极高电导率，降低局部放电接触阻抗，有利于火花放电通道的均匀击穿形成。</text>

    <text x="20" y="220" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">【熔化潜热与耐蚀除阈值】</text>
    <text x="20" y="255" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">难熔元素（Nb熔点2477 ℃，汽化潜热682 kJ/mol）大幅提高合金局部热焓阈值，单脉冲熔蚀体积略受抑制，出粉率略低于纯FeSiB。</text>

    <text x="20" y="390" font-size="18" font-weight="bold" fill="#059669" font-family="Microsoft YaHei, Arial">【实验可比性】</text>
    <text x="20" y="425" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">Liu2024证实两者在2.52 mJ下均能稳定放电，微量Cu/Nb不破坏电火花成球连续性。</text>
  </g>

  <g transform="translate(460, 120)">
    <rect width="360" height="530" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" rx="8"/>
    <rect width="360" height="44" fill="#0284C7" rx="8"/>
    <rect y="30" width="360" height="14" fill="#0284C7"/>
    <text x="20" y="29" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">2. 水淬急冷与非晶形成稳定性</text>

    <text x="20" y="75" font-size="18" font-weight="bold" fill="#0284C7" font-family="Microsoft YaHei, Arial">【正混合焓与微观偏聚】</text>
    <text x="20" y="110" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">Cu与Fe具有+13 kJ/mol正混合焓，热力学上存在分相倾向；在熔滴急冷中易形成局部亚纳米成分涨落区。</text>

    <text x="20" y="220" font-size="18" font-weight="bold" fill="#0284C7" font-family="Microsoft YaHei, Arial">【水介质超高冷速压制】</text>
    <text x="20" y="255" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">去离子水骤冷速率超过10⁶ K/s，有效冻结了Cu的偏聚长大，使得放电粉末仍呈现纯非晶XRD包。</text>

    <text x="20" y="390" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">【未退火前驱体特性】</text>
    <text x="20" y="425" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">Cu/Nb的存在未被晶化激活，反而增加电子散射与微观内应力，导致非晶态损耗略高。</text>
  </g>

  <g transform="translate(860, 120)">
    <rect width="360" height="530" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" rx="8"/>
    <rect width="360" height="44" fill="#334155" rx="8"/>
    <rect y="30" width="360" height="14" fill="#334155"/>
    <text x="20" y="29" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">3. 表面氧化与层间绝缘行为</text>

    <text x="20" y="75" font-size="18" font-weight="bold" fill="#334155" font-family="Microsoft YaHei, Arial">【水热分解氧化动力学】</text>
    <text x="20" y="110" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">放电微区水分解产生高活性自由基，Fe优先形成致密钝化膜；AES确证FeSiB表面约40 nm氧化层。</text>

    <text x="20" y="220" font-size="18" font-weight="bold" fill="#334155" font-family="Microsoft YaHei, Arial">【Nb元素的界面富集】</text>
    <text x="20" y="255" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">Nb属于亲氧强碳化物/氧化物形成元素，高温熔滴表层易偏聚形成微量Nb-O复合物，影响颗粒界面阻抗。</text>

    <text x="20" y="390" font-size="18" font-weight="bold" fill="#64748B" font-family="Microsoft YaHei, Arial">【表征建议】</text>
    <text x="20" y="425" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">建议本科在完成XRD/SEM后，有条件时采用XPS对粉末表层元素价态与氧化膜厚度做半定量验证。</text>
  </g>
</svg>'''
    slides.append(("D1_08_micro_mechanism", s8_svg, "Cu与难熔元素配比对电火花放电蚀除与骤冷凝固的影响：电弧稳定性、水淬急冷非晶保持力及原位氧化层界面行为。"))

    # Slide D1-09: 软磁粉芯在不同应用场景下的关键指标权衡
    s9_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <rect width="1280" height="720" fill="#FFFFFF"/>
  <image href="data:image/png;base64,{logo_b64}" x="1030" y="24" width="190" height="42" preserveAspectRatio="xMidYMid meet"/>
  
  <text x="60" y="45" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">工程应用场景匹配</text>
  <text x="60" y="82" font-size="28" font-weight="bold" fill="#0F172A" font-family="Microsoft YaHei, Arial">软磁粉芯在不同工作频段下的关键性能权衡与选型匹配</text>
  <line x1="60" y1="102" x2="1220" y2="102" stroke="#CBD5E1" stroke-width="1.5"/>

  <!-- 3大工作频段卡片 -->
  <g transform="translate(60, 120)">
    <rect width="360" height="530" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" rx="8"/>
    <rect width="360" height="44" fill="#0352A4" rx="8"/>
    <rect y="30" width="360" height="14" fill="#0352A4"/>
    <text x="20" y="29" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">工频/低频大电流 (&lt;50 kHz)</text>

    <text x="20" y="75" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">【核心指标诉求】</text>
    <text x="20" y="105" font-size="20" font-weight="bold" fill="#0F172A" font-family="Microsoft YaHei, Arial">高饱和磁感 Bs，抗直流偏置</text>
    <text x="20" y="135" font-size="20" fill="#475569" font-family="Microsoft YaHei, Arial">防止电感在大电流偏置下提前饱和失效。</text>

    <line x1="20" y1="170" x2="340" y2="170" stroke="#CBD5E1" stroke-width="1"/>

    <text x="20" y="205" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">【材料适配排序】</text>
    <text x="20" y="240" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">1. 高Fe纳米晶 (Bs~1.85 T) —— 最优潜力</text>
    <text x="20" y="280" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">2. 晶态硅钢 (Bs~2.0 T) —— 成本低廉</text>
    <text x="20" y="320" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">3. FeSiB非晶 (Bs~1.56 T) —— 次选基线</text>

    <line x1="20" y1="360" x2="340" y2="360" stroke="#CBD5E1" stroke-width="1"/>

    <text x="20" y="395" font-size="18" font-weight="bold" fill="#64748B" font-family="Microsoft YaHei, Arial">【应用器件领域】</text>
    <text x="20" y="430" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">PFC升压电感、车载储能滤波电感、光伏大功率逆变电抗器。</text>
  </g>

  <g transform="translate(460, 120)">
    <rect width="360" height="530" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" rx="8"/>
    <rect width="360" height="44" fill="#0284C7" rx="8"/>
    <rect y="30" width="360" height="14" fill="#0284C7"/>
    <text x="20" y="29" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">高频开关电源 (100k~1 MHz)</text>

    <text x="20" y="75" font-size="18" font-weight="bold" fill="#0284C7" font-family="Microsoft YaHei, Arial">【核心指标诉求】</text>
    <text x="20" y="105" font-size="20" font-weight="bold" fill="#0F172A" font-family="Microsoft YaHei, Arial">极低体积损耗 Pcv，高电阻率</text>
    <text x="20" y="135" font-size="20" fill="#475569" font-family="Microsoft YaHei, Arial">高频下涡流损耗占主导，需优异颗粒绝缘。</text>

    <line x1="20" y1="170" x2="340" y2="170" stroke="#CBD5E1" stroke-width="1"/>

    <text x="20" y="205" font-size="18" font-weight="bold" fill="#0284C7" font-family="Microsoft YaHei, Arial">【材料适配排序】</text>
    <text x="20" y="240" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">1. FeSiB非晶粉芯 (59.1 mW/cm³) —— 首选</text>
    <text x="20" y="280" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">2. 退火态纳米晶粉芯 —— 待工艺成熟</text>
    <text x="20" y="320" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">3. 未退火CuNb前驱体 (70.1 mW/cm³) —— 劣势</text>

    <line x1="20" y1="360" x2="340" y2="360" stroke="#CBD5E1" stroke-width="1"/>

    <text x="20" y="395" font-size="18" font-weight="bold" fill="#64748B" font-family="Microsoft YaHei, Arial">【应用器件领域】</text>
    <text x="20" y="430" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">服务器VRM电感、高频DC-DC转换器、宽禁带半导体(GaN/SiC)适配器件。</text>
  </g>

  <g transform="translate(860, 120)">
    <rect width="360" height="530" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" rx="8"/>
    <rect width="360" height="44" fill="#334155" rx="8"/>
    <rect y="30" width="360" height="14" fill="#334155"/>
    <text x="20" y="29" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">特种极端环境应用</text>

    <text x="20" y="75" font-size="18" font-weight="bold" fill="#334155" font-family="Microsoft YaHei, Arial">【核心指标诉求】</text>
    <text x="20" y="105" font-size="20" font-weight="bold" fill="#0F172A" font-family="Microsoft YaHei, Arial">居里温度 Tc，耐蚀与热稳定性</text>
    <text x="20" y="135" font-size="20" fill="#475569" font-family="Microsoft YaHei, Arial">高温(>300 ℃)不退磁，抗高湿盐雾氧化。</text>

    <line x1="20" y1="170" x2="340" y2="170" stroke="#CBD5E1" stroke-width="1"/>

    <text x="20" y="205" font-size="18" font-weight="bold" fill="#334155" font-family="Microsoft YaHei, Arial">【改性适配方向】</text>
    <text x="20" y="240" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">1. 引入微量 Co：提升居里温度至550 ℃以上</text>
    <text x="20" y="280" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">2. 引入微量 Cr：增强钝化耐蚀，但稀释Bs</text>
    <text x="20" y="320" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">3. 难熔元素 (Nb/Mo)：抑制高温热粗化</text>

    <line x1="20" y1="360" x2="340" y2="360" stroke="#CBD5E1" stroke-width="1"/>

    <text x="20" y="395" font-size="18" font-weight="bold" fill="#64748B" font-family="Microsoft YaHei, Arial">【应用器件领域】</text>
    <text x="20" y="430" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">航空航天特种电机、深地钻探高温测井电磁感应头、海洋恶劣环境传感器。</text>
  </g>
</svg>'''
    slides.append(("D1_09_application_tradeoff", s9_svg, "软磁粉芯在不同频段下的关键性能权衡与选型匹配：低频大电流、高频低损耗及特种宽温区应用对比。"))

    # Slide D1-10: 结合本科毕设时间与设备约束的选型决策树
    s10_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <rect width="1280" height="720" fill="#FFFFFF"/>
  <image href="data:image/png;base64,{logo_b64}" x="1030" y="24" width="190" height="42" preserveAspectRatio="xMidYMid meet"/>
  
  <text x="60" y="45" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">毕设可行性决策</text>
  <text x="60" y="82" font-size="28" font-weight="bold" fill="#0F172A" font-family="Microsoft YaHei, Arial">结合毕设周期、设备约束与验证闭环的选型决策树</text>
  <line x1="60" y1="102" x2="1220" y2="102" stroke="#CBD5E1" stroke-width="1.5"/>

  <!-- 决策树结构 -->
  <g transform="translate(60, 115)">
    <!-- 顶部目标 -->
    <rect width="1160" height="60" fill="#0352A4" rx="8"/>
    <text x="30" y="38" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">本科毕设核心任务目标：完成“Fe基非晶薄带放电制粉工艺、粉体形貌物相与基础磁性”全流程验证</text>

    <!-- 决策节点卡片横排 -->
    <!-- 节点1 -->
    <g transform="translate(0, 80)">
      <rect width="360" height="230" fill="#F8FAFC" stroke="#059669" stroke-width="2" rx="8"/>
      <rect width="360" height="38" fill="#059669" rx="8"/>
      <rect y="26" width="360" height="12" fill="#059669"/>
      <text x="16" y="26" font-size="18" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">第一级决策：原材料来源可控性</text>
      
      <text x="16" y="65" font-size="20" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">✔ 采购商业现货薄带 (1K101)</text>
      <text x="16" y="95" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">规格均一（宽50 mm，厚30 μm），成分达标，零前期原料冶炼风险。</text>
      
      <text x="16" y="145" font-size="20" font-weight="bold" fill="#DC2626" font-family="Microsoft YaHei, Arial">✖ 坚决杜绝自主真空熔炼甩带</text>
      <text x="16" y="175" font-size="20" fill="#475569" font-family="Microsoft YaHei, Arial">电弧炉熔炼与喷管甩带成带率低，周期不可控，引入未知成分偏析。</text>
    </g>

    <!-- 节点2 -->
    <g transform="translate(400, 80)">
      <rect width="360" height="230" fill="#F8FAFC" stroke="#0352A4" stroke-width="2" rx="8"/>
      <rect width="360" height="38" fill="#0352A4" rx="8"/>
      <rect y="26" width="360" height="12" fill="#0352A4"/>
      <text x="16" y="26" font-size="18" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">第二级决策：实验变量独立归因</text>
      
      <text x="16" y="65" font-size="20" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">✔ 固定成分，主攻放电物理参数</text>
      <text x="16" y="95" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">以单脉冲能量、电压与介质循环为自变量，建立D50粒径响应方程。</text>
      
      <text x="16" y="145" font-size="20" font-weight="bold" fill="#DC2626" font-family="Microsoft YaHei, Arial">✖ 避免成分与工艺多变量交织</text>
      <text x="16" y="175" font-size="20" fill="#475569" font-family="Microsoft YaHei, Arial">若同时变动Si/B比例与放电电压，实验数据混杂，答辩难以逻辑闭环。</text>
    </g>

    <!-- 节点3 -->
    <g transform="translate(800, 80)">
      <rect width="360" height="230" fill="#F8FAFC" stroke="#0284C7" stroke-width="2" rx="8"/>
      <rect width="360" height="38" fill="#0284C7" rx="8"/>
      <rect y="26" width="360" height="12" fill="#0284C7"/>
      <text x="16" y="26" font-size="18" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">第三级决策：对照验证组设计</text>
      
      <text x="16" y="65" font-size="20" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">✔ 引入 1K107 前驱体做对照</text>
      <text x="16" y="95" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">在完全相同的放电参数下对比成球性与物相，复现并验证Liu2024结论。</text>
      
      <text x="16" y="145" font-size="20" font-weight="bold" fill="#DC2626" font-family="Microsoft YaHei, Arial">✖ 警惕非晶粉末宣称纳米晶</text>
      <text x="16" y="175" font-size="20" fill="#475569" font-family="Microsoft YaHei, Arial">放电粉末必须以XRD物相为准，未做晶化退火前绝不可混淆概念。</text>
    </g>

    <!-- 底部执行共识 -->
    <g transform="translate(0, 330)">
      <rect width="1160" height="190" fill="#EFF6FF" stroke="#0352A4" stroke-width="1.5" rx="8"/>
      <text x="24" y="38" font-size="20" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">■ 毕设委员会评审标准与执行底线：</text>
      <text x="24" y="75" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">1. 【真机实测优先】完成条带水放电制粉、激光粒度测定、XRD物相检索、SEM形貌拍摄，即构成优秀工科毕设实证体系。</text>
      <text x="24" y="115" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">2. 【严禁虚构设备到位】用户装置目前仅确认70 V电源峰值，现有放电波形与脉宽需实测示波器波形，不编造指标。</text>
      <text x="24" y="155" font-size="20" font-weight="bold" fill="#059669" font-family="Microsoft YaHei, Arial">3. 【推荐终审结论】以商业Fe78Si9B13为唯一基线，Fe73.5Si13.5B9Cu1Nb3为备选对照，高Fe路线仅做文献综述对比。</text>
    </g>
  </g>
</svg>'''
    slides.append(("D1_10_decision_tree", s10_svg, "结合毕设周期、设备约束与验证闭环的选型决策树：原料可控性、变量独立归因与对照组设计。"))

    # Slide D1-11: 研究建议与阶段推进里程碑
    s11_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <rect width="1280" height="720" fill="#FFFFFF"/>
  <image href="data:image/png;base64,{logo_b64}" x="1030" y="24" width="190" height="42" preserveAspectRatio="xMidYMid meet"/>
  
  <text x="60" y="45" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">阶段推进规划</text>
  <text x="60" y="82" font-size="28" font-weight="bold" fill="#0F172A" font-family="Microsoft YaHei, Arial">本科课题材料体系选择建议与“制粉-表征-粉芯”推进路线</text>
  <line x1="60" y1="102" x2="1220" y2="102" stroke="#CBD5E1" stroke-width="1.5"/>

  <!-- 3大阶段横排卡片 -->
  <g transform="translate(60, 120)">
    <rect width="360" height="400" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" rx="8"/>
    <rect width="360" height="44" fill="#0352A4" rx="8"/>
    <rect y="30" width="360" height="14" fill="#0352A4"/>
    <text x="20" y="29" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">第一阶段：基线确立与放电 (1~4周)</text>

    <text x="20" y="75" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">【核心任务】</text>
    <text x="20" y="105" font-size="20" font-weight="bold" fill="#0F172A" font-family="Microsoft YaHei, Arial">锁定 Fe78Si9B13 商业条带</text>
    
    <text x="20" y="150" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">【具体实验内容】</text>
    <text x="20" y="180" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">1. 原料初始厚度与XRD纯非晶态检验；</text>
    <text x="20" y="220" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">2. 调试去离子水条带连续送料装置；</text>
    <text x="20" y="260" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">3. 测试不同放电电压下的出粉连续性。</text>

    <text x="20" y="325" font-size="18" font-weight="bold" fill="#059669" font-family="Microsoft YaHei, Arial">【交付里程碑】</text>
    <text x="20" y="355" font-size="20" fill="#059669" font-family="Microsoft YaHei, Arial">稳定获得第一批FeSiB微球粉末样品。</text>
  </g>

  <g transform="translate(460, 120)">
    <rect width="360" height="400" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" rx="8"/>
    <rect width="360" height="44" fill="#0284C7" rx="8"/>
    <rect y="30" width="360" height="14" fill="#0284C7"/>
    <text x="20" y="29" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">第二阶段：微观表征与对照 (5~8周)</text>

    <text x="20" y="75" font-size="18" font-weight="bold" fill="#0284C7" font-family="Microsoft YaHei, Arial">【核心任务】</text>
    <text x="20" y="105" font-size="20" font-weight="bold" fill="#0F172A" font-family="Microsoft YaHei, Arial">物相、形貌表征及成分对照</text>
    
    <text x="20" y="150" font-size="18" font-weight="bold" fill="#0284C7" font-family="Microsoft YaHei, Arial">【具体实验内容】</text>
    <text x="20" y="180" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">1. 激光粒度分析，获取D50与D99分布；</text>
    <text x="20" y="220" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">2. SEM观察粉体球形度与表面光滑度；</text>
    <text x="20" y="260" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">3. 引入1K107对比放电成球性与非晶相。</text>

    <text x="20" y="325" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">【交付里程碑】</text>
    <text x="20" y="355" font-size="20" fill="#0352A4" font-family="Microsoft YaHei, Arial">完成XRD/SEM图谱与粒径响应曲线。</text>
  </g>

  <g transform="translate(860, 120)">
    <rect width="360" height="400" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" rx="8"/>
    <rect width="360" height="44" fill="#334155" rx="8"/>
    <rect y="30" width="360" height="14" fill="#334155"/>
    <text x="20" y="29" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">第三阶段：成型探索与总结 (9~12周)</text>

    <text x="20" y="75" font-size="18" font-weight="bold" fill="#334155" font-family="Microsoft YaHei, Arial">【核心任务】</text>
    <text x="20" y="105" font-size="20" font-weight="bold" fill="#0F172A" font-family="Microsoft YaHei, Arial">粉芯探索、论文撰写与答辩</text>
    
    <text x="20" y="150" font-size="18" font-weight="bold" fill="#334155" font-family="Microsoft YaHei, Arial">【具体实验内容】</text>
    <text x="20" y="180" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">1. 探索树脂绝缘包覆与环形粉芯冷压；</text>
    <text x="20" y="220" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">2. 测定低频有效磁导率与VSM回线；</text>
    <text x="20" y="260" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">3. 整理高Fe前沿对比，撰写答辩PPT。</text>

    <text x="20" y="325" font-size="18" font-weight="bold" fill="#334155" font-family="Microsoft YaHei, Arial">【交付里程碑】</text>
    <text x="20" y="355" font-size="20" fill="#334155" font-family="Microsoft YaHei, Arial">形成证据链严密的本科毕设成果论文。</text>
  </g>

  <!-- 底部警示条 -->
  <g transform="translate(60, 540)">
    <rect width="1160" height="110" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="1.5" rx="6"/>
    <text x="20" y="35" font-size="20" font-weight="bold" fill="#0F172A" font-family="Microsoft YaHei, Arial">■ 实验阶段推进底线原则（拟定方案标明）：</text>
    <text x="20" y="68" font-size="20" fill="#334155" font-family="Microsoft YaHei, Arial">所有未实测环节明确标注为“研究建议”与“拟定工艺路线”；在导师尚未确认甩带与高频损耗测试设备前，绝不虚构现有仪器齐备或承诺达标参数，保持科研工作严谨本色。</text>
  </g>
</svg>'''
    slides.append(("D1_11_roadmap", s11_svg, "本科课题材料体系选择建议与“制粉-表征-粉芯”推进路线规划：三阶段里程碑与严谨推进底线。"))

    return slides
