@echo off
setlocal
cd /d "%~dp0"
python -X utf8 "%~dp0paper_tags.py" --watch
if errorlevel 1 pause
