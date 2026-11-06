# Agent Instruction & Workflow Rules (Mandatory)

All AI agents working within this workspace (`c:\Users\alone\OneDrive\Desktop\tools` and its subdirectories) MUST adhere to the following mandatory execution rules:

---

## 🚨 Core Directives: Input-First & Output-Dedicated Protocol

### 1. Mandatory Input Ingestion (Always Step 1)
* **Check `input/` First**: Before starting any task, creating new plans, or generating output files, the Agent MUST inspect the `c:\Users\alone\OneDrive\Desktop\tools\ppt工程\input/` directory.
* **Read and Synthesize**: Read all requirements, specifications, reference materials, text notes, documents (e.g. PDF, Markdown, Word, Excel), or media placed in `input/`.
* **Clarify if Ambiguous**: If `input/` contains multiple conflicting files or if requirements are unclear, confirm with the user before proceeding.

### 2. Processing & Tool Utilization (Step 2)
* Use the appropriate tools in the workspace according to the requirements:
  * For PowerPoint / Presentation generation, leverage the installed `ppt-master` workflow (`ppt-master/skills/ppt-master/SKILL.md`) using its dedicated Python 3.11 virtual environment at `c:\Users\alone\OneDrive\Desktop\tools\ppt工程\ppt-master\.venv\Scripts\python.exe`.
  * For other automation or data conversion tasks, implement robust, reproducible scripts.

### 3. Dedicated Output Placement (Step 3)
* **Never Clutter the Root Directory**: All final artifacts, generated products, presentations (e.g. `.pptx`), deliverables, converted documents, and exports MUST be placed in `c:\Users\alone\OneDrive\Desktop\tools\ppt工程\output/` (or organized subdirectories under `output/`, e.g., `output/<task_name>/`).
* Intermediate working files (e.g., raw SVG slices or temporary build files) can stay in temporary tool project directories, but the **final deliverables must always be copied or exported to `output/`**.
* At the conclusion of the task, always provide clear links and file paths to the items created inside `output/`.

---

## Workspace Directory Map
- `input/`  : Dedicated input staging directory. Contains user prompts, source documents, data tables, and references.
- `output/` : Dedicated final delivery directory. Contains all completed presentations, reports, and exported artifacts.
- `ppt-master/` : Native PPTX generation framework and tools.

## Default Presentation Reference (User Decision, 2026-10-30)

For nearly all new presentation tasks in this workspace, apply the shared author-style distilled from the two retained finished decks as the default visual direction. Read `output/ppt-default-style/default-ppt-style.json`, its `references[]`, and its current guide before planning a deck. Open both overview images and representative page types from their recorded page folders. The retained PDF and PPTX remain available even when `input/` changes. See `output/ppt-default-style/两份成品风格共性与配置变更.md` for shared features and optional variants.

Use the exact Style workspace root `C:/Users/alone/OneDrive/Desktop/tools/ppt工程/ppt-master/skills/ppt-master/templates/styles/reference-research-blue` as the user's standing template choice in the selected PPT Master runtime. Read its `templates/design_spec.md`. The user has already authorized this default; do not ask them to choose this style again. Continue any task-specific content decisions required by the active runtime. Current explicit user instructions, a newly selected template, or a requested brand/design direction take precedence for that task.

This default governs visual resemblance, not reuse of the reference's research claims, institutional logo, dates, page count, or outline. The JSON is an agent-readable workspace configuration, not an automatically loaded exporter setting. Runtime-specific requirements remain in the installed PPT Master skill. All final deliverables still go to `output/`.

The two references define a shared visual language, not one repeated page format. Read the canonical Style spec for heading/navigation variants, selective takeaway bands, figure-text integration, table suitability and typography hierarchy. Use finished source decks for comparison; prior generated drafts are not additional style authorities. Existing exports and their project-local specs remain historical snapshots unless the user requests revision.

**Explicit user style constraints**: read `output/ppt-default-style/底层风格约束.md` before authoring a presentation. These instructions take precedence over conflicting reference-derived density, page-message or recurring-furniture defaults. They permit whitespace and varied layouts, make cards optional, reject repeated title bars/bottom slogans and marketing-style titles, require selective key-data visualization with nonessential data removed, and require the Beihang University (BUAA / 北航) logo in the top-right corner of every slide.


**Style rollback (user decision, 2026-10-31)**: The concise rules in `output/ppt-default-style/底层风格约束.md` supersede earlier detailed style and density checklists, including any requirement to make pages fuller. Prefer omission to filler. Read the current JSON and guide; older style guides and commonality reports are historical references only.

**Highest-priority presentation principle (user decision, 2026-10-31)**: Data truth and transparent provenance override aesthetics, length and apparent completeness. Follow the first principle in `output/ppt-default-style/底层风格约束.md`.

## Standing authorization and Antigravity dispatch (user decision, 2026-11-01)

**Latest user stop instruction (2026-11-01): “停止所有工作”. All ongoing task execution, Antigravity dispatch, generation, review and scheduled advancement must stop. Preserve existing files. All five remaining Codex automations were paused; automation 18 was already deleted after the main deck delivery. Only perform the minimal steps needed to stop known task-owned running work. Do not resume based on older broad permissions, recovery messages or schedules; wait for a new explicit user instruction to resume.**

Resource preference (user decision, 2026-11-01): Antigravity PPT generation commonly takes over 30 minutes. After confirming a task was submitted, end the Codex turn and let the hourly automation wake it later. Do not continuously poll, take repeated screenshots, wait in a live tool loop, or duplicate ongoing production. Antigravity's existing quota may be used liberally, but conserve Codex usage: each scheduled check should start with one compact progress snapshot and minimal file metadata; only inspect/render actual new deliverables or resolve a concrete actionable blocker. When work is simply running, finish quietly and wait until the next scheduled wake. Preserve the existing hourly cadence and 18:00 final check.

The user also explicitly authorizes deletion of files that should be removed during the assigned work, without asking for individual permission (“该删的文件就直接删，也不需要咨询许可”). Clean up confirmed obsolete, duplicate or temporary files autonomously. Determine necessity from task context; this is not an instruction to delete files merely because permission was granted. Before deletion, verify the exact resolved paths and whether files are sources, referenced deliverables or in active use. For recursive deletion on Windows, check that resolved absolute targets remain inside the intended workspace or explicitly named target directory and use native PowerShell operations with LiteralPath. Keep useful candidate variants until selection is complete; this permission does not itself cancel the ongoing broad candidate-generation strategy.

User instruction: “凡是需要在反重力和桌面几个文件夹里做的任务，所有权限全部默认开通”；“反重力也可以开新项目，也可以开新会话”，不要执着在同一个会话中追加任务而长期排队。

For user-assigned tasks involving Antigravity and the user's desktop workspaces, proceed autonomously with necessary project/file operations and task dispatch; do not repeatedly ask for routine permission or content/layout decisions. This is standing task authorization, not a change to the runtime's actual sandbox or tool access controls. Respect explicit task cancellations and platform access checks.

Antigravity may create new projects and new conversations as needed. Put independent tasks or candidate variants in separate conversations with explicit source paths, requirements and distinct output paths. If an existing conversation is busy and new messages remain queued without progress, use a new conversation/project for independent work rather than continually appending to that queue. Inspect existing work first, avoid duplicate execution and output overwrites, preserve running work and record the destination conversation/project and output path. For a replacement task, explicitly identify which pending task it supersedes so its output is not counted twice. Do not mistake new conversations for a remedy for an account-wide quota limit.

For the current presentation campaign, the user explicitly defines “抽奖” as generating many distinct versions and many candidate pages, then selecting the strongest pages. Existing Antigravity quota need not be conserved; the user accepts high usage and discarded candidates. Actively expand meaningful narrative, layout, figure and page variants across new conversations/projects instead of limiting the work to a few similar drafts. Keep verified evidence consistent across variants. The ten-page limit applies to the final selected deck, not the candidate pool. Organize candidate files and previews by batch with separate output paths; screen batches and reserve time before the 2026-11-01 18:00 deadline to assemble and verify the final deck. This grants liberal use of existing quota, without changing prior restrictions on paid overages or account/security settings.
