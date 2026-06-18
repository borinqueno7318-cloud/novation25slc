@echo off
setlocal ENABLEDELAYEDEXPANSION

REM ============================================================
REM FILE: init_repo_v2.bat
REM PURPOSE: Initialize git repository INSIDE the project folder.
REM          No parent-folder assumptions. No pushd failures.
REM          Safe, idempotent, non-destructive.
REM ROOT: This script must be located in:
REM        C:\Dev\Novation25SLC_Cubase15_Runtime\tools\
REM ============================================================

REM Detect project root automatically
set SCRIPT_DIR=%~dp0
set ROOT=%SCRIPT_DIR%..
set ROOT=%ROOT:~0,-1%

REM Normalize path (remove trailing backslash)
for %%I in ("%ROOT%") do set ROOT=%%~fI

REM Log directory
set LOG_DIR=%ROOT%\logs\structure
set LOG_FILE=%LOG_DIR%\init_repo_v2.log

if not exist "%LOG_DIR%" mkdir "%LOG_DIR%"

echo ============================================================ >> "%LOG_FILE%"
echo %DATE% %TIME% [INFO] init_repo_v2 started >> "%LOG_FILE%"
echo Project root detected as: %ROOT% >> "%LOG_FILE%"

REM ------------------------------------------------------------
REM Create required directories
REM ------------------------------------------------------------
call :ensure_dir "%ROOT%\docs"
call :ensure_dir "%ROOT%\archive"
call :ensure_dir "%ROOT%\src"
call :ensure_dir "%ROOT%\src\sci001_hardware"
call :ensure_dir "%ROOT%\src\sci002_midi_service"
call :ensure_dir "%ROOT%\src\sci003_event_system"
call :ensure_dir "%ROOT%\src\sci004_state_engine"
call :ensure_dir "%ROOT%\src\sci005_cubase_bridge"
call :ensure_dir "%ROOT%\src\sci006_user_interface"
call :ensure_dir "%ROOT%\src\sci007_runtime_orchestration"
call :ensure_dir "%ROOT%\src\sci008_validation_framework"
call :ensure_dir "%ROOT%\src\tools"

call :ensure_dir "%ROOT%\tests"
call :ensure_dir "%ROOT%\tests\unit"
call :ensure_dir "%ROOT%\tests\integration"
call :ensure_dir "%ROOT%\tests\harness"

call :ensure_dir "%ROOT%\logs"
call :ensure_dir "%ROOT%\logs\runtime"
call :ensure_dir "%ROOT%\logs\validation"

call :ensure_dir "%ROOT%\config"

REM ------------------------------------------------------------
REM Create housekeeping files
REM ------------------------------------------------------------
call :ensure_file "%ROOT%\.gitignore" "GITIGNORE"
call :ensure_file "%ROOT%\.gitattributes" "GITATTR"
call :ensure_file "%ROOT%\CHANGELOG.md" "CHANGELOG"
call :ensure_file "%ROOT%\docs\HARDWARE_FACTS_v1_0.md" "HARDWARE"
call :ensure_file "%ROOT%\docs\SESSION_HANDOFF_INITIAL.md" "EMPTY"

REM ------------------------------------------------------------
REM Initialize Git inside the project root
REM ------------------------------------------------------------
pushd "%ROOT%" >nul

git rev-parse --is-inside-work-tree >nul 2>&1
if errorlevel 1 (
    echo %DATE% %TIME% [GIT] Initializing git repository >> "%LOG_FILE%"
    git init >> "%LOG_FILE%" 2>&1
    git config user.name "Developer"
    git config user.email "dev@example.com"
    git add . >> "%LOG_FILE%" 2>&1
    git commit -m "chore(init): project skeleton and docs" >> "%LOG_FILE%" 2>&1
    git branch -M main >> "%LOG_FILE%" 2>&1
    git checkout -b develop >> "%LOG_FILE%" 2>&1
    echo %DATE% %TIME% [GIT] Git repository initialized successfully >> "%LOG_FILE%"
) else (
    echo %DATE% %TIME% [GIT] Git repository already exists >> "%LOG_FILE%"
)

popd >nul

echo %DATE% %TIME% [INFO] init_repo_v2 completed >> "%LOG_FILE%"
echo Initialization complete. See %LOG_FILE% for details.
echo.

goto :eof

:ensure_dir
set TARGET=%~1
if exist "%TARGET%" (
    echo %DATE% %TIME% [OK] DIR exists: "%TARGET%" >> "%LOG_FILE%"
) else (
    mkdir "%TARGET%" 2>nul
    if exist "%TARGET%" (
        echo %DATE% %TIME% [CREATE] DIR created: "%TARGET%" >> "%LOG_FILE%"
    ) else (
        echo %DATE% %TIME% [ERROR] Failed to create DIR: "%TARGET%" >> "%LOG_FILE%"
    )
)
goto :eof

:ensure_file
set TARGET=%~1
set TYPE=%~2
if exist "%TARGET%" (
    echo %DATE% %TIME% [OK] FILE exists: "%TARGET%" >> "%LOG_FILE%"
) else (
    if "%TYPE%"=="GITIGNORE" (
        echo __pycache__/ > "%TARGET%"
        echo *.py[cod] >> "%TARGET%"
        echo logs/ >> "%TARGET%"
        echo .vscode/ >> "%TARGET%"
        echo .idea/ >> "%TARGET%"
    ) else if "%TYPE%"=="GITATTR" (
        echo * text=auto > "%TARGET%"
        echo *.py text eol=lf >> "%TARGET%"
    ) else if "%TYPE%"=="CHANGELOG" (
        echo # Changelog > "%TARGET%"
        echo All notable changes will be documented here. >> "%TARGET%"
    ) else if "%TYPE%"=="HARDWARE" (
        echo Hardware facts placeholder. >> "%TARGET%"
    ) else (
        echo. > "%TARGET%"
    )
    echo %DATE% %TIME% [CREATE] FILE created: "%TARGET%" >> "%LOG_FILE%"
)
goto :eof
