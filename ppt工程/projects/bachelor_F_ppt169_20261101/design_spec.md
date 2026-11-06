<!-- ppt-master-schema: design-spec/v1 -->
# bachelor_F - Design Spec

## I. Project Information

| Item | Value |
| --- | --- |
| Project Name | bachelor_F |
| Canvas Format | PPT 16:9 (1280×720) |
| Page Count | 24 |
| Target Audience | 毕业设计答辩委员会、材料学院导师组与评阅专家 |
| Communication Intent | 呈现同工艺放电制粉原始能量-D50/D99、非晶粉芯同工艺损耗对照、XRD/TEM/AES/CAFM实测图表与体系边界核验数据集 |
| Desired Audience Outcome | 认可同工艺放电制粉与粉芯实测直接证据的权威性，理解能量-粒径标度律与损耗分离机理，严格遵守证据边界与防重复计算红线 |
| Core Message / Ask / Action | 锁定商业Fe78Si9B13水放电同工艺基准；严格区分未退火非晶前驱体与FINEMET纳米晶；严禁跨工况跨量纲混排；支持本科阶段以常规FeSiB低能放电为唯一闭环起点 |
| Delivery Context | 本科毕设材料选型独立候选池批次F（可编辑PPTX、高保真矢量SVG、逐页预览与数据源） |
| Artifact Afterlife | 供Codex统一挑页拼装10页主汇报及终稿科学审核 |
| Reading Mode | Presenter |
| Content Strategy | 结论先行、学术自然、证据透明、大图设计、严防数据套叠 |
| Design Style | reference-research-blue（科研蓝白、留白充裕、关键标签突出、北航规范） |
| AI Image Acquisition Path | Not applicable |
| Generation Mode | Split (Draft F1: 12 Slides + Draft F2: 12 Slides) |
| Spec Refinement | 严格遵循底层风格约束（正文与表格字号 >= 20pt，关键标签 >= 18pt，标题 28-32pt，每页右上角北航Logo） |
| Speaker Notes | Enabled |
| Custom Animations | Disabled |
| Narration Audio | Disabled |
| Created Date | 2026-11-01 |

## II. Canvas Specification

| Property | Value |
| --- | --- |
| Format | PPT 16:9 |
| Dimensions | 1280×720 |
| viewBox | `0 0 1280 720` |
| Margins | Left 60, Right 60, Top 40, Bottom 40 |
| Content Area | 1160×640 |

## III. Visual Theme

### Theme Style

- **Mode**: style
- **Visual style**: reference-research-blue
- **Theme**: Academic Research & Engineering Rigor
- **Tone**: Rigorous, transparent, objective, clean

### Color Scheme

| Role | HEX | Purpose |
| --- | --- | --- |
| Background | #FFFFFF | 主页面背景 |
| Primary Navy | #0F4C81 | 标题、核心主干、表格表头、重点卡片边框 |
| Accent Blue | #0284C7 | 标签、高频频响标注、次级重点 |
| Accent Red | #DC2626 | 边界红线警示、晶态对照组、禁止外推规则 |
| Slate Dark | #0F172A | 正文主体文字、重点数据值 |
| Slate Body | #1E293B | 次级正文与表格主体文字 (>=20pt) |
| Slate Muted | #475569 | 辅助注释说明与度量衡单位 (>=18pt) |
| Card Fill | #F8FAFC | 内容容器卡片背景 |
| Alert Fill | #FFFBEB | 警示边界卡片背景 |
| Success Fill | #F0FDF4 | 优选基线指标卡片背景 |

## IV. Typography System

### Font Plan

| Role | Character (Reference) | Primary | English if non-English | Fallback tail |
| --- | --- | --- | --- | --- |
| Title | Bold, clean, academic | Microsoft YaHei | Arial | sans-serif |
| Body | Clear, readable, standard | Microsoft YaHei | Arial | sans-serif |

- **Title stack**: Microsoft YaHei, Arial, sans-serif
- **Body stack**: Microsoft YaHei, Arial, sans-serif

### Font Size Hierarchy

| Purpose | Size |
| --- | --- |
| Page title | 30 |
| Section heading | 28 |
| Subtitle | 22 |
| Card title | 21 |
| Body | 20 |
| Table cell | 20 |
| Key label | 18 |
| Footnote | 15 |

## V. Layout Principles

### Deck-wide Direction

- **Hierarchy direction**: 顶部主标题与分类标签 + 右上角北航Logo + 中部大图/双栏核心内容区 + 底部文献出处与页码
- **Composition tendency**: 封面权威大图、参数表格网格化、标度律散点与拟合曲线图、微观结构多栏对比、损耗分离公式模型化、红线矩阵对垒化
- **Cross-page continuity**: 严格统一蓝白科研基调、统一每页右上BUAA Logo、统一标题高度与字号规范
- **Spacing posture**: 留白充裕、拒绝字号缩水硬塞、正文与表格主体绝不低于20pt、关键标签绝不低于18pt

## VI. Icon Usage Specification

| Icon Path | Suitable Scenarios |
| --- | --- |
| none | 采用语义化几何色块、数据曲线与纯净排版，避免多余装饰性图标 |

## VIII. Image Resource List

| Filename | Dimensions | Ratio | Purpose | Type | Image pattern | Crop Policy | Acquire Via | Status | Reference | text_policy | page_role |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| buaa_logo.png | 170x42 | 40:10 | 北京航空航天大学校徽标识 | logo | contained-logo | no-crop | user | existing | default-ppt-style | none | all |
| Liu2024-p03.png | 800x600 | 4:3 | Liu2024 制粉装置与参数原文页 | figure | document-page | no-crop | user | existing | Liu2024 JMPT | none | P02 |
| Liu2024-p05.png | 800x600 | 4:3 | Liu2024 粒度与微观组织原文页 | figure | document-page | no-crop | user | existing | Liu2024 JMPT | none | P04 |
| Liu2024-p08.png | 800x600 | 4:3 | Liu2024 磁粉芯损耗测试原文页 | figure | document-page | no-crop | user | existing | Liu2024 JMPT | none | P15 |
| Liu2024-p09.png | 800x600 | 4:3 | Liu2024 XRD 与高频测试原文页 | figure | document-page | no-crop | user | existing | Liu2024 JMPT | none | P07 |

## IX. Content Outline

### Part 1: Draft F1 - 同工艺制粉能量与粉末组织演化证据候选集 (Slides 01–12)

#### Slide 01 - 批次F候选稿1 封面与执行总览
- **Audience move**: 确立制粉工艺直接证据链的核心地位，展示三大执行基线与结论先行总揽
- **Relationships**: none

#### Slide 02 - 条带正极水介质放电制粉装置原理与回路参数
- **Audience move**: 掌握放电制粉物理硬件架构，严格区分间隙放电20V与用户电源70V峰值概念
- **Relationships**: contrast

#### Slide 03 - Liu2024 放电单脉冲能量 (1.08–2.52 mJ) 与粒径分布参数表
- **Audience move**: 审阅4组精确放电工况量化表，理解单脉冲能量与D50/D99对应关系
- **Relationships**: order

#### Slide 04 - 放电能量调控粒度标度律图表 (Dmax = 1297.14 · E^0.72)
- **Audience move**: 把握能量与熔滴剥离尺度的幂律调控规律，指导本科小能量工况选择
- **Relationships**: link

#### Slide 05 - 放电粉末高球形度 (>99.3%) 证据与传统制粉方法横向对比
- **Audience move**: 对比水雾化/气雾化/球磨缺陷，认识薄带放电高球形度对绝缘包覆的保护价值
- **Relationships**: contrast

#### Slide 06 - 薄带电极与块体电极放电熔池剥离动力学对比
- **Audience move**: 理解几何无侧向约束消除重铸层、水介质>10^6 K/s超急冷锁死非晶的本质
- **Relationships**: contrast

#### Slide 07 - 2.52 mJ 强放电下 FeSiB 与 FeSiBCuNb 粉末 XRD 非晶保留证据
- **Audience move**: 核验最大放电能量下非晶弥散包峰位，确立FeSiBCuNb为非晶前驱体事实
- **Relationships**: contrast

#### Slide 08 - 典型单颗粒微观组织与选区电子衍射 (TEM/SAED) 截面分析
- **Audience move**: 观察单颗粒截面无晶格条纹与漫散非晶衍射环，厘清单颗粒局部证据边界
- **Relationships**: link

#### Slide 09 - 水介质原位生成约 40 nm 富氧绝缘纳米层 AES 深度剖析证据
- **Audience move**: 审定水分子界面电热分解原位氧化机制与表面40 nm轻元素富集实测
- **Relationships**: link

#### Slide 10 - CAFM 绝缘特性与粉体体积电阻率超 3 个数量级跃升实测证据
- **Audience move**: 对比原位绝缘粉与商用粉电阻率（2132.8 vs 0.3 Ω·cm），掌握高频低损物理基础
- **Relationships**: contrast

#### Slide 11 - 条带母材与放电粉末室温饱和磁化强度 (Ms) 恒定性证据
- **Audience move**: 确认微秒级放电抑制元素烧损与微区成分偏析，保证母带本征磁性完整传承
- **Relationships**: link

#### Slide 12 - 制粉环节全证据闭环链路与本科实验复现边界红线
- **Audience move**: 综合第一部分全部证据矩阵，掌握本科低能量起步实验与防伪实证规范
- **Relationships**: order

### Part 2: Draft F2 - 同工艺非晶磁粉芯高频损耗与体系边界核验候选集 (Slides 13–24)

#### Slide 13 - 批次F候选稿2 封面与执行总览
- **Audience move**: 确立同工艺粉芯损耗对比基准，明确未退火前驱体与外部体系边界核验原则
- **Relationships**: none

#### Slide 14 - 同工艺非晶软磁粉芯 (SMC) 标准制备全流程与固化参数
- **Audience move**: 掌握1 wt%酚醛树脂、800 MPa与400℃双阶退火标准流程，建立工艺绑定约束
- **Relationships**: order

#### Slide 15 - 100 kHz / 50 mT 下同工艺磁粉芯体积损耗 (Pcv) 直接对照大图
- **Audience move**: 审定FeSiB-SS (59.1)、FeSiBCuNb-SS (70.1)与晶态 (122.6) 直接实测对照
- **Relationships**: contrast

#### Slide 16 - 非晶磁粉芯损耗分离物理机制 (Ph 与 Pe 协同抑制)
- **Audience move**: 理解高致密度降低磁滞损耗与微细微球/原位纳米层切断涡流回路的物理机理
- **Relationships**: link

#### Slide 17 - 磁导率频谱特性与 110 MHz 频响保持实测及严正纠偏说明
- **Audience move**: 纠正概念：110 MHz是磁导率保持测试而非低损耗测试，严禁偷换概念
- **Relationships**: contrast

#### Slide 18 - 非晶磁粉芯直流偏置叠加特性与压坯密度实测核验
- **Audience move**: 掌握5.61 g/cm³高密度与分布式气隙对提升抗直流偏置饱和特性的工程意义
- **Relationships**: link

#### Slide 19 - 严正辨析：未纳米晶化非晶前驱体粉芯 vs 致密退火态 FINEMET
- **Audience move**: 认识400℃纯非晶与550℃退火两相纳米晶的本质区别，禁止以70.1贬低FINEMET
- **Relationships**: contrast

#### Slide 20 - 介质与原料不可通约性：煤油+铸态FePCBSi vs 水+非晶薄带
- **Audience move**: 严正解耦JMST煤油铸体放电与JMPT水介质条带放电，禁止两文参数杂交
- **Relationships**: contrast

#### Slide 21 - 高Fe路线外部基准核验：Kubota2011 真实参数与DSC温差辨析
- **Audience move**: 明晰带材工频损耗不可与高频粉芯排序，辨析DSC放热峰差不等于退火温区
- **Relationships**: contrast

#### Slide 22 - 高Fe退火窗口反例：Li2021 12s 超快加热与专用装备依赖度
- **Audience move**: 了解微合金化拓宽温区创新，认清自制秒级快热装备对本科阶段的刚性制约
- **Relationships**: contrast

#### Slide 23 - 跨工况/跨量纲不可比性核查与独立证据严禁重复计算红线表
- **Audience move**: 逐项对照R01–R05审计红线，牢记学术诚信第一原则，坚决杜绝虚构计算
- **Relationships**: order

#### Slide 24 - 选型论证全景证据链决策支撑与本科实验最小验证闭环
- **Audience move**: 获取最终材料选型决策支持：优先1K101、暂缓高Fe路线、确立最小实验闭环
- **Relationships**: order

## X. Speaker Notes Strategy

- **Audience focus**: 针对毕业设计评委老师关切的“实验是否真实、证据是否独立、工况是否同条件、本科能否落地”进行逐条清晰阐释。
- **Delivery pacing**: 每页陈述核心结论，图表数据直观对应，严格依据核验事实库，不回避设备条件未完全具备的客观现状。
- **Provenance citations**: 关键页面现场可追溯原文DOI、图表号与对应PDF页码，展现扎实透明的学术作风。
