@echo off
setlocal
set "SCRIPT_DIR=%~dp0"
python "%SCRIPT_DIR%update_project.py" %*
exit /b %ERRORLEVEL%
