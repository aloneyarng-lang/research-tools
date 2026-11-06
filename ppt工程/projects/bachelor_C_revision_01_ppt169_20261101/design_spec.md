# Design Specification: 本科毕设实验方案精选候选（首轮修订版 revision_01）

## I. Style Overview
- **Project**: `bachelor_C_revision_01_ppt169_20261101`
- **Canvas**: PPT 16:9 (`1280×720` px)
- **Visual Style**: `reference-research-blue` (白底科研蓝风格，大字号排版，留白充足，严禁叠字，杜绝口号)
- **Style Archetype**: 学术报告与实验方案候选，精简大字，严守事实证据边界
- **Primary Language**: `zh-CN`

## II. Communication Plan
- **Audience**: 本科毕业设计评审专家、导师组及后续 Codex 总装拼装流程
- **Objective**: 提供 3 张大字版核心实验方案候选页（拟定最小实验矩阵、粉末表征闭环、自制条带与成分研究分支），作为高可读性精选模块供 Codex 自由调取拼装
- **Tone**: 严谨求是、工科规范、数据可溯源、清晰克制

## III. Color Palette
| Color Role | Hex Value | Semantic Meaning |
|---|---|---|
| Background | `#FFFFFF` | 纯白主底色 |
| Primary Blue | `#0352A4` | 页面主标题、主流程节点、核心表头 |
| Dark Blue | `#145396` | 卡片边框、二级标题、次级强调 |
| Light Blue Accent | `#F4F7FB` | 表格斑马纹、卡片填充背景 |
| Alert Accent | `#C00000` | 警示红、前置门槛与科学边界提醒 |
| Primary Text | `#0F172A` | 正文主文字（极深青灰） |
| Secondary Text | `#475569` | 注释、标签与次要说明文字 |

## IV. Typography
依据 `CRITICAL-CORRECTIONS.md` 实际审查标准（SVG px × 0.75 = PPT pt）：
- **Font Family**: `Microsoft YaHei`, `Arial`, sans-serif
- **Slide Title**: `40px` (PowerPoint 30pt), bold
- **Section / Card Title**: `24px` (PowerPoint 18pt), bold
- **Body & Table Text**: `28px` (PowerPoint 21pt)
- **Key Tag / Label Text**: `24px` (PowerPoint 18pt)
- **Source / Footnote**: `20px` (PowerPoint 15pt)
- **Line Spacing**: 行距必须 $\ge 38\text{px}$，避免垂直挤压与叠字现象
- **Text Volume**: 每页主要正文字数严格控制在 150–220 汉字，严禁通过缩字堆砌内容

## V. Layout Grid
- **Canvas Size**: 1280 × 720 px
- **Margin Left/Right**: 60 px (Content width: 1160 px)
- **Header Top**: y = 40 px, Title at (60, 75)
- **BUAA Logo**: Top-right corner (1050, 30, 160×36)
- **Main Working Region**: y = 120 px to 640 px
- **Footnote / Source Line**: y = 665 px

## VI. Images & Visual Assets
| Image ID | File Path | Usage | Placement |
|---|---|---|---|
| buaa_logo | images/buaa_logo.png | 北航校徽标牌 | 每页右上角 (x=1050, y=30, w=160, h=36) |

## VII. Page Rhythm & Slide Roster
- **Slide 01**: `slide_01.svg` (role: content) — 拟定最小实验矩阵（单变量能量调控设计建议）
- **Slide 02**: `slide_02.svg` (role: content) — 粉末表征验证闭环（微观结构与基础磁性）
- **Slide 03**: `slide_03.svg` (role: content) — 自制条带与成分研究分支（前置条件与阶段里程碑）

## VIII. Slide Details
- **Slide 01**:
  - 左侧：3档拟定能量阶梯矩阵表（低/中/高各3次独立运行，共9组，标明为设计建议）；
  - 右侧：基线参数固定卡片（固定商用Fe78Si9B13、原料批次、介质与电极几何，示波器波形积分计算能量）；
  - 边界：70V仅为电源峰值，不填无依据脉宽、电导率及粒度保证。
- **Slide 02**:
  - 三栏横向递进卡片：1. 粒度与形貌表征；2. 物相与热分析（XRD+DSC）；3. 基础静态磁性（VSM）；
  - 底部警示横条：科学边界说明（XRD弥散峰不代表100%非晶；VSM不能直接推断交流损耗；粉芯为后续拓展）；
  - 真实性控制：不承诺已依托某校级平台。
- **Slide 03**:
  - 左侧：基线先行与成分扩展双硬前置条件（限定同Fe-Si-B家族微调；甩带验证就绪+成分实测可用）；
  - 右侧：阶段里程碑推进路线（四阶段进阶，不写2026届、不写固定14周）；
  - 边界：自制配方为待验证建议，先验证条带再制粉。

## IX. Content Outline

### Part 1: 本科实验方案精选候选

#### Slide 01 - 拟定最小实验矩阵（单变量能量调控设计建议）
- **Audience move**: 呈现单变量控制下的最小实验矩阵设计建议，固定基准成分，拟定三档能量与平行取样，不作无依据许诺
- **Relationships**: none
- **Composition**: 左侧三档拟定能量矩阵表，右侧实验设计原则与边界控制卡片，底部数据说明
- **Title**: 拟定最小实验矩阵（单变量能量调控设计建议）
- **Core message**: 固定商用Fe78Si9B13基线，拟定低/中/高三档能量共9组实验，待波形实测调定
- **Content**: 3档拟定能量档位、3次独立运行、考核记录指标、固定基准、单变量控制、波形积分定义、70V峰值边界提醒

#### Slide 02 - 粉末表征验证闭环（微观结构与基础磁性）
- **Audience move**: 建立从粒径形貌、物相热分析到静态磁性的完整闭环，客观标明科学证据边界
- **Relationships**: sequence
- **Composition**: 三栏横向递进卡片结构，底部科学事实与拓展说明横条，页脚设备预约说明
- **Title**: 粉末表征验证闭环（微观结构与基础磁性）
- **Core message**: 激光粒度+SEM观察微球，XRD+DSC分析物相，VSM同条件对比母带与微粉
- **Content**: 粒度分析、SEM形貌、XRD弥散峰、DSC晶化温度、VSM测试Ms与Hc、弥散峰非100%非晶提醒、VSM不直接推断交流损耗说明

#### Slide 03 - 自制条带与成分研究分支（前置条件与阶段里程碑）
- **Audience move**: 确立基线先行原则，设立严格准入门槛，以阶段里程碑逻辑稳妥推进毕设
- **Relationships**: hierarchy
- **Composition**: 双栏大卡片布局，左侧前置门槛与成分限定，右侧课题推进四阶段里程碑
- **Title**: 自制条带与成分研究分支（前置条件与阶段里程碑）
- **Core message**: 先行建立商用带基线，成分研究限定同家族并严守甩带成形与精确检测双硬门槛
- **Content**: 基线先行、限定同家族微调、甩带非晶验证门槛、成分分析门槛、四阶段推进里程碑、不设固定14周声明

## X. Validation Criteria
- 严格通过 `svg_quality_checker.py`；
- 所有正文/表格文字 $\ge 28\text{px}$，标签 $\ge 24\text{px}$，来源 $\ge 20\text{px}$；
- 真实渲染预览检验，无重叠文字，留白充分。

