@echo off
REM km Windows wrapper that demonstrates cross-platform adaptation

REM Get the directory where this batch file is located
set "SCRIPT_DIR=%~dp0"

REM Call the main Python script with all arguments
python "%SCRIPT_DIR%km.py" %*
