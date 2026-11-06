---
name: input-output-workflow
description: Read inputs and save deliverables within the owning project, using its input/ and output/ directories.
---

# Project-local input and output

Resolve the owning project first. The tools directory contains independent projects.

For presentation tasks, the project root is `C:/Users/alone/OneDrive/Desktop/tools/ppt工程`:
- Read sources from `ppt工程/input/`.
- Save all related deliverables, previews and source projects together in `ppt工程/output/<task-name>/`.
- Use `ppt工程/ppt-master/skills/ppt-master/SKILL.md` and `ppt工程/ppt-master/.venv/Scripts/python.exe` for PPT Master tasks.
- Do not create `tools/output/` or `tools/input/` for PPT tasks based on the current working directory.

Other tasks use their owning project's input/ and output/ directories. Explicit user destinations take precedence. Resolve paths from the project or script location and provide links to actual deliverables.
