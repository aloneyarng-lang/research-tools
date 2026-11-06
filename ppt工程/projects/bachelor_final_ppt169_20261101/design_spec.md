<!-- ppt-master-schema: design-spec/v1 -->
# Bachelor Alloy Selection - Design Spec

## I. Project Information

| Item | Value |
| --- | --- |
| Project Name | bachelor_final_ppt169_20261101 |
| Canvas Format | PPT 16:9, 1280 × 720 |
| Page Count | 9 |
| Primary Language | zh-CN |
| Target Audience | 本科毕业设计指导教师与课题组 |
| Communication Intent | 先明确成分体系推荐，再用同流程原始研究及组织状态解释比较，最后给出拟议实验 |
| Desired Audience Outcome | 判断Fe–Si–B主线、CuNb对照和高Fe扩展各自适用条件，能据此讨论开题 |
| Core Message / Ask / Action | 以Fe78Si9B13所属Fe–Si–B非晶体系作为条带水中放电制粉工艺基线，先验证粉末特征，CuNb为可选对照，高Fe按具体组织与处理条件拓展 |
| Delivery Context | 中文学术汇报，2026-11-01 18:00前交付本地可编辑PPTX与PDF |
| Artifact Afterlife | 供用户编辑、向导师汇报、追溯文献与后续agent继续工作 |
| Reading Mode | balanced |
| Content Strategy | 只采用已核验的原文和明确标注的建议；候选页选择拼装、精简而不编造或跨态拼接极值 |
| Design Style | 用户既定reference-research-blue，白底蓝色层级，少量红色强调，逐页右上北航校徽 |
| AI Image Acquisition Path | not applicable |
| Generation Mode | continuous |
| Spec Refinement | disabled |
| Speaker Notes | enabled — workflow default，包含条件与页码来源 |
| Custom Animations | disabled — final Stage-2 proactive policy，便于静态审核 |
| Narration Audio | disabled — workflow default |
| Created Date | 2026-11-01 |

- **Template Application**: 采用已安装reference-research-blue Style的视觉语言，不复用参考稿科学主张；根据B/F/C/I候选的实际内容择页拼装，全部对象Slide-local。

## II. Canvas Specification

| Property | Value |
| --- | --- |
| Format | PPT 16:9 |
| Dimensions | 1280 × 720 |
| viewBox | `0 0 1280 720` |
| Margins | 左右60px，主体上120px、下660px；来源底部保留 |
| Content Area | 60,120 至1220,650 |

## III. Visual Theme

### Theme Style
- **Mode**: custom
- **Mode Behavior**: 结论先行，随后比较状态与直接证据；明确文献、判断和拟议实验的不同地位。
- **Visual style**: custom
- **Visual Style Behavior**: 采用成品蓝白科研风格，图表占主幅，留白允许；正文不靠缩字适配，按信息选择图文、对照、流程和矩阵。
- **Theme**: Fe基非晶条带放电制粉的本科选型
- **Tone**: 简洁、可追溯、条件明确的学术表达

### Color Scheme
| Role | HEX | Purpose |
| --- | --- | --- |
| Background | #FFFFFF | 白底 |
| Secondary background | #F1F5F9 | 少量信息承载 |
| Primary | #0352A4 | 标题、主系列 |
| Accent | #C00000 | 关键边界或第二系列 |
| Secondary accent | #2E6FB3 | 对照 |
| Body text | #263445 | 正文 |
| Secondary text | #64748B | 来源与说明 |
| Divider | #CBD5E1 | 表格与细线 |

## IV. Typography System

### Font Plan
| Role | Character (Reference) | Primary | English if non-English | Fallback tail |
| --- | --- | --- | --- | --- |
| Title | 清晰粗体 | Microsoft YaHei | Arial | sans-serif |
| Body | 清晰常规体 | Microsoft YaHei | Arial | sans-serif |
- **Title stack**: Microsoft YaHei, Arial
- **Body stack**: Microsoft YaHei, Arial

### Font Size Hierarchy
| Purpose | Anchor Size (px) |
| --- | ---: |
| Title | 40 |
| Body | 28 |
| Subtitle | 30 |
| Label | 24 |
| Annotation | 20 |

## V. Layout Principles

结论页采用推荐主线与对照/拓展的层级；组织页用两侧定性示意；路线页用连续流程和相邻限定；数据页用大图；XRD使用原图完整坐标；实验页用拟议矩阵及表征闭环。校徽每页右上，不与标题冲突。标题自然简短，不重复口号或固定底栏。

## VI. Icon Usage Specification
- **Primary bundled library**: none

| Icon Path | Suitable Scenarios |
| --- | --- |

## VIII. Image Resource List

| Filename | Dimensions | Ratio | Purpose | Type | Image pattern | Crop Policy | Acquire Via | Status | Reference | text_policy | page_role |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| buaa_logo.png | 674 × 149 | 4.52 | 用户要求每页校徽 | Logo | 右上小幅完整标识 | no-crop | user | Existing | 用户Style项目已准备校徽 | 原图文字保留 | identity |
| liu2024_fig5a_xrd.png | 592 × 633 | 0.94 | 真实条带与粉末XRD对照 | Scientific figure | 左侧大幅完整原始子图，右侧两条边界 | no-crop | user | Existing | 本地Liu2024 JMPT原PDF第9页Fig5(a)，F批提取，Codex已对照原图 | 原坐标与图例保留 | evidence |

## IX. Content Outline

#### Slide 01 - 本科毕设的成分体系选择
- **Audience move**: 从多个配方待选到明确FeSiB主线、CuNb对照、高Fe扩展
- **Relationships**: contrast，三条路线按本任务定位对比
- **Composition**: 以B revision02推荐页为起点，主线突出，另两路线简短
- **Title**: 本科毕设的成分体系选择
- **Core message**: 推荐Fe78Si9B13作为水中条带制粉基线，推荐是任务匹配判断而非普适性能排名
- **Content**: FeSiB直接同路线证据；同流程粉芯测点FeSiB-SS损耗较低但粒度密度不同；采用三元基线先研究工艺；CuNb可做对照；高Fe具高Bs带材证据但尚无本次同流程粉芯对照，视条件再拓展
- **Fact IDs**: F001,F005,F008,F012,F014

#### Slide 02 - Cu/Nb体系的优势依赖组织状态
- **Audience move**: 从含CuNb等同纳米晶到理解成分与组织状态需要分开
- **Relationships**: contrast，受控晶化路线与本次保持非晶的制粉路线
- **Composition**: B revision02第4页简化为两侧定性组织示意与三行文字
- **Title**: Cu/Nb体系的优势依赖组织状态
- **Core message**: Cu影响形核、Nb抑制长大；不能仅凭化学式将放电粉末称为已纳米晶化FINEMET
- **Content**: Cu影响形核；Nb抑制晶粒长大；具体收益依赖受控组织；FeSiB与CuNb放电粉末均呈非晶XRD特征，先比较粉末状态
- **Fact IDs**: F005,F011

#### Slide 03 - 文献路线与本课题范围
- **Audience move**: 从抽象材料名到条带水中放电制粉的具体研究对象
- **Relationships**: order，条带正极与旋转石墨负极在水中放电后得到粉末，再表征；粉芯是条件扩展
- **Composition**: 从I第3页保留实验配置事实，重排为简洁流程与相邻条件
- **Title**: 文献路线与本课题范围
- **Core message**: 与用户拟议流程直接匹配的是条带水介质放电证据；文献装置不等同现有装置
- **Content**: 两种商业非晶条带50mm宽30μm厚；条带正极、旋转石墨负极、去离子水；先制粉与SEM/粒度/XRD/DSC/VSM，粉芯压制与交流测试为可选扩展；已知70V仅电源峰值，能量需波形标定
- **Fact IDs**: F001,F002,F006

#### Slide 04 - 单脉冲能量与粒径的文献对照
- **Audience move**: 从参数可调的猜想到一组可追溯的同材料四工况数据
- **Relationships**: none
- **Composition**: F revision02第1页大图，右侧简短实测范围及不可直接复现的限定
- **Title**: 单脉冲能量与粒径的文献对照
- **Core message**: 同一FeSiB条带中四个能量点对应不同粒径，适合先研究工艺效应
- **Content**: E=1.08,1.56,1.98,2.52mJ；D50=3.9,4.5,5.0,5.9μm；D99=12.5,14.3,15.8,17.7μm；文献数据不是本装置验收指标
- **Visualization**: energy-size，数值X轴散点连线，两系列共享0–20μm轴；线仅连接实测点
- **Native-ready**: energy-size=yes
- **Fact IDs**: F003

#### Slide 05 - 原文XRD：粉末的非晶特征
- **Audience move**: 从成分命名到实际相态证据及其检测边界
- **Relationships**: contrast，FeSiB/CuNb弥散特征与晶态FeSi衍射峰
- **Composition**: 真实Fig5a为主图，右侧简短相态说明
- **Title**: 原文XRD：粉末的非晶特征
- **Core message**: 此文CuNb粉末仍为非晶前驱体，不能当最优纳米晶FINEMET
- **Content**: 2.52mJ对应原始Fig5a；两非晶成分粉末弥散特征；不能量化为全样100%非晶，晶态FeSi为对照
- **Images**: liu2024_fig5a_xrd.png，完整保留原子图坐标与图例
- **Fact IDs**: F005

#### Slide 06 - 同流程粉芯损耗对照
- **Audience move**: 从跨论文材料排名到同论文有限工况比较
- **Relationships**: contrast，三种粉芯同测点比较
- **Composition**: F revision02第2页横条主图与右侧制备条件
- **Title**: 同流程粉芯损耗对照
- **Core message**: 此流程此测点FeSiB-SS损耗较低，不能外推所有组织与频率
- **Content**: 100kHz50mT，59.1/70.1/122.6mW/cm³；1wt%酚醛800MPa，N₂423K1h及673K1h，几何9.7/4.8/5mm；粒度密度仍不同，不证明成分单一因果，不否定优化纳米晶
- **Visualization**: core-loss，横向条形，基线0、轴范围0–140，三类对应59.1/70.1/122.6
- **Native-ready**: core-loss=yes
- **Fact IDs**: F006,F008

#### Slide 07 - 高Fe路线的收益与处理条件
- **Audience move**: 从高Fe一概窄窗口到具体配方与具体工艺的条件判断
- **Relationships**: contrast，两篇带材研究处理条件并列
- **Composition**: B revision02第3页双栏，删重复口号与夸大外推
- **Title**: 高Fe路线的收益与处理条件
- **Core message**: 高Bs是可见收益，适配组织控制是研究工作，不是禁止高Fe的普遍结论
- **Content**: Kubota Fe85Si2B8P4Cu1带材600s处理Bs1.85T，Hc<10A/m445–465℃，两次析晶间隔>130℃另论；Li Fe85.5B10Si2P2C0.5 12s快退火Bs1.87T，470–520℃Hc约12A/m；不能跨状态替代水中粉末实验
- **Fact IDs**: F012,F013,F014,F015

#### Slide 08 - 建议先做三档能量的独立重复
- **Audience move**: 从选材结论到可讨论的最小实验设计
- **Relationships**: none
- **Composition**: C revision01第1页矩阵与右侧控制变量，简化标题
- **Title**: 建议先做三档能量的独立重复
- **Core message**: 固定Fe78Si9B13，先用实测能量控制工艺变量，9次运行是建议
- **Content**: 三档实测能量各3次独立运行；记录D50/D90/产粉量及波形；固定电极几何、介质、采样；档位取决真实装置，非照抄文献
- **Visualization**: experiment-matrix，拟议低中高三档与重复次数、记录指标的语义表格
- **Native-ready**: experiment-matrix=yes

#### Slide 09 - 表征闭环与选题结论
- **Audience move**: 从建议方案到清楚知道怎样检验推荐是否适合本毕设
- **Relationships**: membership，粉末验证包含粒度形貌、相态热学、基础磁性三部分
- **Composition**: C revision01第2页三列，底部仅一条与选型相关的结论
- **Title**: 表征闭环与选题结论
- **Core message**: 先完成粉末证据闭环，成分比较和粉芯应用在条件满足后扩展
- **Content**: SEM/粒度看粒径形貌；XRD/DSC看相态与晶化；VSM同温同场比较Ms/Hc；静态VSM不能证明交流损耗；推荐FeSiB基线，CuNb对照可选，高Fe按热处理条件拓展，设备预约状态尚需落实

## X. Speaker Notes Requirements
- **Generation**: enabled
- **Filename**: match each SVG filename under notes/
- **Content**: 依据最终SVG解释选择逻辑、测试状态和局限，逐页指出原文PDF页码和图表；不朗读制作过程，绝不添加未核实的当前仪器或采购信息
- **Total duration**: 约10分钟，随实际内容调整，不填充
- **Notes style**: formal
- **Presentation purpose**: 支持本科毕设成分体系选题讨论
