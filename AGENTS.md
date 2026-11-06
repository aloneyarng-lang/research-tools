# Project routing

This directory contains independent projects. For presentation/PPT tasks, use `ppt工程/` as the project root and read `ppt工程/AGENTS.md`.

PPT sources belong in `ppt工程/input/`; deliverables and task source projects belong in `ppt工程/output/<task-name>/`. Never create a shared `tools/output/` for PPT tasks. Resolve output paths from the owning project, not the shell working directory. Other projects use their own input/output directories or the user's explicit destination.

Literature acquisition tasks use literature-download/SKILL.md and literature-download/scripts/literature.py. Keep literature data in the research project's own directory; this skill folder contains reusable tools only.
