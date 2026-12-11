@echo off
title Shot board
cd /d "%~dp0..\.."
uv run python tools/board/board.py
if errorlevel 1 pause
