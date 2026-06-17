@echo off
title SERTOR_kV - Skin Evaluation tool for RadioTherapy (kV)
color 1F
cls
echo.
echo  ============================================================
echo   SERTOR_kV
echo   Skin Evaluation tool for RadioTherapy
echo   kV Bilingual Edition (ES + EN)
echo  ============================================================
echo.
echo  Optional AI module:
echo    set ANTHROPIC_API_KEY=sk-ant-...   (Claude)
echo    set OPENAI_API_KEY=sk-...          (OpenAI)
echo.
echo  Starting local server on http://localhost:8001
echo  Press Ctrl-C to stop.
echo.

REM Resolve repository root (one level up from scripts/)
cd /d "%~dp0.."

REM Try Python launcher (py), fall back to python on PATH
where py >nul 2>nul
if %ERRORLEVEL% EQU 0 (
    py -3 src\server.py
) else (
    python src\server.py
)

pause
