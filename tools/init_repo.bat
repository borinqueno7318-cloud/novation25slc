@echo off
setlocal ENABLEDELAYEDEXPANSION

REM ============================================================
REM FILE: init_repo.bat
REM PURPOSE: Initialize git repository, create housekeeping files,
REM          archive prototypes, and make initial commit.
REM USAGE: Run from the folder that will contain Novation25SLC_Cubase15_Runtime
REM        or run from inside Novation25SLC_Cubase15_Runtime.
REM NOTE: This script is idempotent and non-destructive.
REM ============================================================

REM Root project folder
set ROOT=Novation25SLC_Cubase15_Runtime

REM Paths
set TOOLS_DIR=%ROOT%\tools
set DOCS_DIR=%ROOT%\docs
set SRC_DIR=%ROOT%\src
set ARCHIVE_DIR=%ROOT%\archive
set LOG_DIR=%ROOT%\logs\structure
set LOG_FILE=%LOG_DIR%\init_repo.log

REM Ensure root exists
if not exist "%ROOT%" (
    mkdir "%ROOT%"
)

REM Ensure tools dir exists
if not exist "%TOOLS_DIR%" (
    mkdir "%TOOLS_DIR%"
)

REM Create log dir
if not exist "%LOG_DIR%" (
    mkdir "%LOG_DIR%"
)

echo %DATE% %TIME% [INFO] init_repo started >> "%LOG_FILE%"

REM Create docs and archive
call :ensure_dir "%DOCS_DIR%"
call :ensure_dir "%ARCHIVE_DIR%"

REM Create src skeleton (minimal)
call :ensure_dir "%SRC_DIR%"
call :ensure_dir "%SRC_DIR%\sci001_hardware"
call :ensure_dir "%SRC_DIR%\sci002_midi_service"
call :ensure_dir "%SRC_DIR%\sci003_event_system"
call :ensure_dir "%SRC_DIR%\sci004_state_engine"
call :ensure_dir "%SRC_DIR%\sci005_cubase_bridge"
call :ensure_dir "%SRC_DIR%\sci006_user_interface"
call :ensure_dir "%SRC_DIR%\sci007_runtime_orchestration"
call :ensure_dir "%SRC_DIR%\sci008_validation_framework"
call :ensure_dir "%SRC_DIR%\tools"

REM Create tests and logs
call :ensure_dir "%ROOT%\tests"
call :ensure_dir "%ROOT%\tests\unit"
call :ensure_dir "%ROOT%\tests\integration"
call :ensure_dir "%ROOT%\tests\harness"
call :ensure_dir "%ROOT%\logs"
call :ensure_dir "%ROOT%\logs\runtime"
call :ensure_dir "%ROOT%\logs\validation"

REM Create config
call :ensure_dir "%ROOT%\config"

REM Create housekeeping files
call :ensure_file "%ROOT%\.gitignore" "PYTHON"
call :ensure_file "%ROOT%\.gitattributes" "GITATTR"
call :ensure_file "%ROOT%\CHANGELOG.md" "CHANGELOG"
call :ensure_file "%DOCS_DIR%\HARDWARE_FACTS_v1_0.md" "HARDWARE_FACTS"
call :ensure_file "%DOCS_DIR%\PROJECT_MASTER_PROMPT_v1_0.md" "PLACEHOLDER"
call :ensure_file "%DOCS_DIR%\SCI_IMPLEMENTATION_BLUEPRINT_v1_0.md" "PLACEHOLDER"
call :ensure_file "%DOCS_DIR%\SCI_OWNERSHIP_ALLOCATION_v1_0.md" "PLACEHOLDER"
call :ensure_file "%DOCS_DIR%\PROJECT_FILE_STRUCTURE_v1_0.md" "PLACEHOLDER"
call :ensure_file "%DOCS_DIR%\BUILD_SEQUENCE_v1_0.md" "PLACEHOLDER"
call :ensure_file "%DOCS_DIR%\SESSION_HANDOFF_INITIAL.md" "PLACEHOLDER"

REM Copy prototypes if present in current folder (user must place them in a folder named prototypes)
if exist "prototypes\25SLC_HW_VALIDATION_HARNESS_v3_0_STABLE.py" (
    copy /Y "prototypes\25SLC_HW_VALIDATION_HARNESS_v3_0_STABLE.py" "%ARCHIVE_DIR%\25SLC_HW_VALIDATION_HARNESS_v3_0_STABLE__archived.py" >> "%LOG_FILE%"
    echo %DATE% %TIME% [ARCHIVE] Copied prototype 25SLC_HW_VALIDATION_HARNESS_v3_0_STABLE.py >> "%LOG_FILE%"
) else (
    echo %DATE% %TIME% [INFO] Prototype 25SLC_HW_VALIDATION_HARNESS_v3_0_STABLE.py not found in prototypes\ >> "%LOG_FILE%"
)

if exist "prototypes\RUNTIME_CORE_v1_0_1_LED_SEQUENCE_FIX.py" (
    copy /Y "prototypes\RUNTIME_CORE_v1_0_1_LED_SEQUENCE_FIX.py" "%ARCHIVE_DIR%\RUNTIME_CORE_v1_0_1_LED_SEQUENCE_FIX__archived.py" >> "%LOG_FILE%"
    echo %DATE% %TIME% [ARCHIVE] Copied prototype RUNTIME_CORE_v1_0_1_LED_SEQUENCE_FIX.py >> "%LOG_FILE%"
) else (
    echo %DATE% %TIME% [INFO] Prototype RUNTIME_CORE_v1_0_1_LED_SEQUENCE_FIX.py not found in prototypes\ >> "%LOG_FILE%"
)

REM Initialize git if not already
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
    echo %DATE% %TIME% [GIT] Repository initialized and initial commit created >> "%LOG_FILE%"
) else (
    echo %DATE% %TIME% [GIT] Git repository already initialized >> "%LOG_FILE%"
)
popd >nul

echo %DATE% %TIME% [INFO] init_repo completed >> "%LOG_FILE%"
echo.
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
    if "%TYPE%"=="PYTHON" (
        echo # Placeholder Python file > "%TARGET%"
    ) else if "%TYPE%"=="GITATTR" (
        echo * text=auto > "%TARGET%"
        echo *.py text eol=lf >> "%TARGET%"
    ) else if "%TYPE%"=="CHANGELOG" (
        echo # Changelog > "%TARGET%"
        echo All notable changes to this project will be documented in this file. >> "%TARGET%"
    ) else if "%TYPE%"=="HARDWARE_FACTS" (
        echo Hardware facts placeholder. Replace with authoritative hardware facts. > "%TARGET%"
    ) else (
        echo.>"%TARGET%"
    )
    if exist "%TARGET%" (
        echo %DATE% %TIME% [CREATE] FILE created: "%TARGET%" >> "%LOG_FILE%"
    ) else (
        echo %DATE% %TIME% [ERROR] Failed to create FILE: "%TARGET%" >> "%LOG_FILE%"
    )
)
goto :eof
