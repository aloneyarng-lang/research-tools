# Tools 工作空间规范与协作指引

欢迎来到 `tools` 工作空间！本目录旨在通过 AI Agent 与自动化脚本完成各类任务处理与成品交付（如通过 `ppt-master` 生成原生 PPT、文档转换、数据处理等）。

---

## 📁 目录架构说明

```
tools/
├── input/         # 【输入区】存放用户提供的原始材料、需求说明、参考文件等
├── output/        # 【输出区】所有生成的最终产品、交付文稿、导出的文件均存放在此
├── ppt-master/    # 原生 PowerPoint AI 生成与编辑工作流项目
├── AGENTS.md      # 面向所有 AI Agent 的强制执行规范
├── README.md      # 本文档（工作空间说明与使用指引）
└── .agents/       # Agent 技能库与自动化规则
```

---

## 📋 Agent 工作流核心规范（所有 Agent 必须遵循）

所有在此工作空间工作的 AI Agent（包括 Antigravity、Claude Code、Cursor、Windsurf、Codex 等），必须严格执行以下 **「输入提取 ➔ 任务处理 ➔ 成果交付」** 三步原则：

### 1. 第一步：优先读取 `input/` 内容
* 在执行任何任务或生成新内容前，**必须首先检查并读取 `input/` 文件夹**。
* 检查 `input/` 中是否存在待处理的源文件（如 `.md`, `.txt`, `.pdf`, `.docx`, `.xlsx`, 需求提示等）。
* 充分理解 `input/` 中所包含的任务目标、风格要求与素材内容。

### 2. 第二步：按需调用工具与执行任务
* 根据 `input/` 中的要求与内容规划解决方案。
* 若涉及 PPT 制作或设计，优先调用 `ppt-master` 工作流及其专属 Python 虚拟环境（`ppt-master/.venv`）。
* 数据转换或处理过程中，保证中间过程清晰、规范。

### 3. 第三步：将所有交付产物保存到 `output/`
* **所有最终生成的产品、文档、演示文稿（如 `.pptx`）、导出文件均必须统一输出到 `output/` 文件夹中**（可按任务名或时间戳建立子文件夹）。
* 严禁将最终产品散落在项目根目录或其他临时文件夹。
* 任务完成后，向用户提供清晰的交付说明及 `output/` 中对应文件的快速访问路径。

---

## 💡 用户使用提示

1. **投递材料**：将您需要处理的文件（报告、PDF、大纲要求等）直接放入 [`input/`](./input/)。
2. **下达指令**：向 AI 助手发送指令，例如：“*请根据 input 里的需求和材料生成一份汇报 PPT*”。
3. **获取成果**：生成完毕后，请在 [`output/`](./output/) 文件夹中查收您的最终成品。

## 默认 PPT 风格

后续在本工作区制作 PPT，默认参照同一作者的两份成品：卤化物固态电解质PDF和有机太阳能电池PPTX。沿用白底、深蓝层级、微软雅黑、蓝色分组和红色行内重点，以文献图和邻近解释组织页面。标题可采用蓝底白字或蓝字章节导航配横线；黄字结论条按页面内容选用。

已保留独立参考副本，清理或更换 input 内容不会移除这套参考。详见 [风格规范与配置说明](output/ppt-default-style/风格规范与配置说明.md)、[默认配置](output/ppt-default-style/default-ppt-style.json) 和 [参考页面总览](output/ppt-default-style/reference-overview.png)。新的明确风格要求可覆盖本次任务的默认设置。该设置通过 Agent 入口规则生效，不是 PowerPoint 软件的全局主题。

双参考分析阶段规范为 [风格规范v2](output/ppt-default-style/风格规范v2.md)。此次更新见 [两份成品共性与配置变更](output/ppt-default-style/两份成品风格共性与配置变更.md)，新增稿的 [15页总览](output/ppt-default-style/references/solar-organic/reference-overview.png) 可与原稿并排参考。

最新使用 [风格规范v3](output/ppt-default-style/风格规范v3.md)和[用户底层风格约束](output/ppt-default-style/底层风格约束.md)：卡片可选、允许大留白、版式和标题/底部处理可变、关键数据图表化、删除非关键数据、采用自然学术标题。这些明确要求优先于参考稿的布局惯例。


2026-10-31：默认风格已恢复为[简短约束](output/ppt-default-style/底层风格约束.md)，宁缺毋滥。此前复杂风格细则不再叠加执行。
