#!/usr/bin/env bash
# ============================================================
# FILE: init_repo.sh
# PURPOSE: Initialize git repository, create housekeeping files,
#          archive prototypes, and make initial commit.
# USAGE: Run from the folder that will contain Novation25SLC_Cubase15_Runtime
# NOTE: This script is idempotent and non-destructive.
# ============================================================

set -euo pipefail

ROOT="Novation25SLC_Cubase15_Runtime"
TOOLS_DIR="$ROOT/tools"
DOCS_DIR="$ROOT/docs"
SRC_DIR="$ROOT/src"
ARCHIVE_DIR="$ROOT/archive"
LOG_DIR="$ROOT/logs/structure"
LOG_FILE="$LOG_DIR/init_repo.log"

mkdir -p "$TOOLS_DIR" "$DOCS_DIR" "$SRC_DIR" "$ARCHIVE_DIR" "$LOG_DIR"

echo "$(date) [INFO] init_repo started" >> "$LOG_FILE"

# Create src skeleton
mkdir -p "$SRC_DIR/sci001_hardware" \
         "$SRC_DIR/sci002_midi_service" \
         "$SRC_DIR/sci003_event_system" \
         "$SRC_DIR/sci004_state_engine" \
         "$SRC_DIR/sci005_cubase_bridge" \
         "$SRC_DIR/sci006_user_interface" \
         "$SRC_DIR/sci007_runtime_orchestration" \
         "$SRC_DIR/sci008_validation_framework" \
         "$SRC_DIR/tools"

# Tests and logs
mkdir -p "$ROOT/tests/unit" "$ROOT/tests/integration" "$ROOT/tests/harness"
mkdir -p "$ROOT/logs/runtime" "$ROOT/logs/validation"

# Config
mkdir -p "$ROOT/config"

# Housekeeping files
: > "$ROOT/.gitignore"
cat > "$ROOT/.gitignore" <<'EOF'
# Python
__pycache__/
*.py[cod]
*.pyo
*.pyd
env/
venv/
.env
*.egg-info/
dist/
build/

# Logs
logs/
*.log

# IDE
.vscode/
.idea/

# OS
Thumbs.db
.DS_Store
EOF

: > "$ROOT/.gitattributes"
cat > "$ROOT/.gitattributes" <<'EOF'
* text=auto
*.py text eol=lf
EOF

: > "$ROOT/CHANGELOG.md"
cat > "$ROOT/CHANGELOG.md" <<'EOF'
# Changelog

All notable changes to this project will be documented in this file.
EOF

: > "$DOCS_DIR/HARDWARE_FACTS_v1_0.md"
echo "$(date) [INFO] Created hardware facts placeholder" >> "$LOG_FILE"

# Archive prototypes if present in ./prototypes
if [ -f "prototypes/25SLC_HW_VALIDATION_HARNESS_v3_0_STABLE.py" ]; then
    cp "prototypes/25SLC_HW_VALIDATION_HARNESS_v3_0_STABLE.py" "$ARCHIVE_DIR/25SLC_HW_VALIDATION_HARNESS_v3_0_STABLE__archived.py"
    echo "$(date) [ARCHIVE] Copied prototype 25SLC_HW_VALIDATION_HARNESS_v3_0_STABLE.py" >> "$LOG_FILE"
else
    echo "$(date) [INFO] Prototype 25SLC_HW_VALIDATION_HARNESS_v3_0_STABLE.py not found in prototypes/" >> "$LOG_FILE"
fi

if [ -f "prototypes/RUNTIME_CORE_v1_0_1_LED_SEQUENCE_FIX.py" ]; then
    cp "prototypes/RUNTIME_CORE_v1_0_1_LED_SEQUENCE_FIX.py" "$ARCHIVE_DIR/RUNTIME_CORE_v1_0_1_LED_SEQUENCE_FIX__archived.py"
    echo "$(date) [ARCHIVE] Copied prototype RUNTIME_CORE_v1_0_1_LED_SEQUENCE_FIX.py" >> "$LOG_FILE"
else
    echo "$(date) [INFO] Prototype RUNTIME_CORE_v1_0_1_LED_SEQUENCE_FIX.py not found in prototypes/" >> "$LOG_FILE"
fi

# Initialize git if not already
pushd "$ROOT" >/dev/null
if ! git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
    echo "$(date) [GIT] Initializing git repository" >> "$LOG_FILE"
    git init >> "$LOG_FILE" 2>&1
    git config user.name "Developer"
    git config user.email "dev@example.com"
    git add . >> "$LOG_FILE" 2>&1
    git commit -m "chore(init): project skeleton and docs" >> "$LOG_FILE" 2>&1
    git branch -M main >> "$LOG_FILE" 2>&1
    git checkout -b develop >> "$LOG_FILE" 2>&1
    echo "$(date) [GIT] Repository initialized and initial commit created" >> "$LOG_FILE"
else
    echo "$(date) [GIT] Git repository already initialized" >> "$LOG_FILE"
fi
popd >/dev/null

echo "$(date) [INFO] init_repo completed" >> "$LOG_FILE"
echo "Initialization complete. See $LOG_FILE for details."
