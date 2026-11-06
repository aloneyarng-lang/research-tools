<!-- ppt-master-schema: design-spec/v1 -->
# bachelor_C - Design Spec

## I. Project Information

| Item | Value |
| --- | --- |
| Project Name | bachelor_C |
| Canvas Format | PPT 16:9 (1280×720) |
| Page Count | 6 |
| Target Audience | 毕业设计评审答辩委员会与导师组 |
| Communication Intent | 建立Fe基非晶条带脉冲放电制粉工艺与性能闭环的本科毕设拟定方案 |
| Desired Audience Outcome | 认可固定商用FeSiB基准的单变量工艺研究路径、严谨的边界声明及可控的停止/拓展条件 |
| Core Message / Ask / Action | 固定商用Fe78Si9B13基准成分，攻克放电能量-粒径-相态-软磁性能关联闭环；严禁未验先称，严格阶段终止与成分微调前置门槛 |
| Delivery Context | 本科毕业设计开题与方案论证答辩（可编辑PPTX与展示PDF） |
| Artifact Afterlife | 供Codex后期整合、评审答辩及实验记录建档 |
| Reading Mode | Presenter |
| Content Strategy | 结论先行、直接证据标定、最小可行实验矩阵、逐级验证闭环、双向熔断机制 |
| Design Style | reference-research-blue（科研蓝白、自然简洁、数据透明、版式多样） |
| AI Image Acquisition Path | Not applicable |
| Generation Mode | Continuous |
| Spec Refinement | Refined with strict evidence bounds and 20pt font rules |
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
| Primary | #0352A4 | 标题、核心主干、表格表头、重点卡片边框 |
| Accent | #C00000 | 警示边界、硬性前置条件、熔断准则重点提示 |
| Body text | #0F172A | 正文主体文字、数据数值 |
| Neutral Light | #F8FAFC | 卡片背景、数据底色 |
| Border | #CBD5E1 | 容器边框、分隔线 |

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
| Page title | 34 |
| Section heading | 28 |
| Subtitle | 24 |
| Card title | 22 |
| Body | 20 |
| Annotation | 18 |

## V. Layout Principles

### Deck-wide Direction

- **Hierarchy direction**: 顶部导航与主标题 + 右上北航Logo + 中部实质内容区 + 底部证据/状态注记
- **Composition tendency**: 封面居中权威、文献数据双栏对比、矩阵表格网格化、闭环流程卡片化、准则对垒化、时间甘特条目化
- **Cross-page continuity**: 严格统一蓝白底色、统一每页右上BUAA Logo、统一标题高度与字号规范
- **Spacing posture**: 呼吸留白、字距舒适、不缩字硬塞、正文与表格主体不低于20pt

## VI. Icon Usage Specification

| Icon Path | Suitable Scenarios |
| --- | --- |
| none | 采用语义化几何形状与纯净版式，避免非必要装饰性图标 |

## VIII. Image Resource List

| Filename | Dimensions | Ratio | Purpose | Type | Image pattern | Crop Policy | Acquire Via | Status | Reference | text_policy | page_role |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| buaa_logo.png | 160x36 | 40:9 | 北京航空航天大学校徽标识 | logo | contained-logo | no-crop | user | existing | default-ppt-style | none | all |

## IX. Content Outline

### Part 1: 本科实验方案设计

#### Slide 01 - 课题目标与技术闭环逻辑
- **Audience move**: 确立本科毕设开题方案的核心主旨：以固定商用FeSiB条带为起点，研究能量-粒径-相态-软磁闭环，明确原料与设备处于拟定状态
- **Relationships**: none
- **Composition**: 权威学术蓝白封面，主副标题分明，包含毕设归属、原则边界卡片与北航Logo
- **Title**: 脉冲放电条带制粉工艺与性能闭环实验方案（拟定）
- **Core message**: 以商用Fe78Si9B13非晶条带为单一基准，建立放电能量-粒径-相态-软磁性能可控闭环
- **Content**: 课题名称、副标题、汇报人与单位、三项核心原则（固定基准、单变量控制、严禁未验先称）、实验状态声明

#### Slide 02 - 文献工艺基线与放电参数约束
- **Audience move**: 呈现直接文献真实数据，警示70V电源峰值不可等同放电条件，建立物理能量定义
- **Relationships**: contrast
- **Composition**: 双栏对比布局：左侧文献四组能量-粒径精确数据表，右侧三项放电物理约束与边界警示
- **Title**: 文献工艺基线与放电参数约束（直接证据分析）
- **Core message**: 文献证明FeSiB在1.08~2.52 mJ下D50为3.9~5.9 μm且保持非晶；真实放电能量须由波形积分获得
- **Content**: Liu等2024年JMPT四组工况数据、非晶XRD结果、70V峰值与放电间隙电压区别、单脉冲能量积分公式、富氧层单颗粒证据边界

#### Slide 03 - 第一阶段最小实验矩阵（拟定方案）
- **Audience move**: 提出本科毕设切实可行的单变量实验矩阵，明确工艺固定条件与取样重复性规范
- **Relationships**: order
- **Composition**: 上部固定工艺基准卡片，下部拟定4组放电能量梯度矩阵表格与取样质控规范
- **Title**: 第一阶段最小实验矩阵（单变量能量控制拟定方案）
- **Core message**: 固定商用Fe78Si9B13条带与去离子水介质，通过阶梯调谐放电参数开展平行实验
- **Content**: 固定原料与介质条件、4组拟定放电工况表（Low/Mid-Low/Mid-High/High）、实时示波器电流电压波形监测、收集洗涤与防氧化干燥规范

#### Slide 04 - 结构、形貌与磁性能表征验证闭环
- **Audience move**: 建立从粉末物理形貌到软磁性能的四级闭环表征链条，强调公共平台预约前置性
- **Relationships**: link
- **Composition**: 四阶段流程递进卡片（粒度形貌、物相晶化、静态磁性、粉芯动态损耗），底部平台状态声明
- **Title**: 结构、形貌与磁性能表征验证闭环
- **Core message**: 串联激光粒度仪、SEM/EDS、XRD、DSC与VSM，形成完整的可解释性证据链
- **Content**: 激光粒度D10-D99分布、SEM微球球形度、XRD非晶弥散峰与DSC晶化温区、VSM饱和磁化强度Ms测试、文献粉芯对照与公共平台预约前提

#### Slide 05 - 阶段终止准则与后续成分扩展前置门槛
- **Audience move**: 建立学术风控机制：明确第一阶段停止条件，对导师可能的成分微调要求设置刚性前提
- **Relationships**: contrast
- **Composition**: 左右对垒卡片：左侧三项阶段终止/熔断准则，右侧两项成分微调前置硬性门槛
- **Title**: 阶段终止准则与后续成分扩展前置门槛
- **Core message**: 工艺遇阻或收敛时果断停止实验转入成文；成分微调严格限定在同家族且必须具备甩带与检测条件
- **Content**: 放电失稳熔断、严重析晶熔断、工艺收敛交付条件；FeSiB家族限定、自主非晶甩带验证门槛、ICP/XRF成分检测门槛

#### Slide 06 - 毕设时间节点规划与潜在风险应对预案
- **Audience move**: 展示本科毕业设计14周执行路线与工程应急预案，保障论文高质量按期完成
- **Relationships**: order
- **Composition**: 上部14周四阶段横向时间轴，下部三项关键工程风险与对应解决对策
- **Title**: 毕设时间节点规划与潜在风险应对预案
- **Core message**: 14周四阶段分步推进，制定断带、粉体氧化及仪器排队等明确工程预案
- **Content**: 准备标定阶段(W1-3)、放电初筛阶段(W4-7)、性能闭环阶段(W8-11)、论文撰写阶段(W12-14)；送带张力优化、真空防氧化干燥、核心指标优先策略

## X. Speaker Notes Requirements

- **Generation**: Enabled
- **Filename**: match each SVG filename under `notes/`
- **Content**: Detailed academic defense rationale, evidence provenance, experimental execution details
