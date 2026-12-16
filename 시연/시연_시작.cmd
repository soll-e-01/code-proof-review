@echo off
rem code-proof demo launcher. Double-click to start.
rem Opens in Windows Terminal (maximized) when it is not already running there.
setlocal
if not defined WT_SESSION (
  where wt.exe >nul 2>nul && (
    start "" wt.exe -w new -M --title "code-proof demo" cmd /c ""%~f0" %*"
    exit /b
  )
)
chcp 65001 >nul
set "PATH=%USERPROFILE%\.elan\bin;%PATH%"
set "PYEXE=%LOCALAPPDATA%\Programs\Python\Python312\python.exe"
if not exist "%PYEXE%" set "PYEXE=python"
cd /d "%~dp0.."
"%PYEXE%" -I -X utf8 "%~dp0demo.py" %*
endlocal
