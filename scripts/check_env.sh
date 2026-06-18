#!/usr/bin/env bash
# Checks and installs all required tools for the DJTU thesis workflow.
# Run this before validate.py or build_docx.py.
#
# SECURITY NOTES:
#   - sudo is used ONLY to run: apt-get install -y pandoc (or dnf equivalent).
#   - sudo is NOT used for any other purpose in this script.
#   - pip installs run as the current user (--user), no sudo needed.
#   - No external scripts are fetched or auto-executed.
#   - This script detects non-interactive environments and never hangs on input.

set -euo pipefail

SKILL_DIR="$(cd "$(dirname "$0")/.." && pwd)"
REQUIREMENTS="${SKILL_DIR}/references/requirements.txt"

echo "=== DJTU Thesis Tool — Environment Check ==="
echo ""

MISSING=0

# ── Python 3 ──────────────────────────────────────────────────────────────────
if command -v python3 &>/dev/null; then
    PY_VER=$(python3 --version 2>&1)
    echo "[OK] Python3 found: $PY_VER"
else
    echo "[MISSING] Python3 not found."
    echo "  Install via: sudo apt install python3 python3-pip"
    MISSING=1
fi

# ── pip ───────────────────────────────────────────────────────────────────────
if command -v pip3 &>/dev/null || command -v pip &>/dev/null; then
    echo "[OK] pip found."
else
    echo "[MISSING] pip not found. Installing via ensurepip..."
    python3 -m ensurepip --upgrade || { echo "[ERROR] Could not install pip."; MISSING=1; }
fi

# ── pandoc ────────────────────────────────────────────────────────────────────
if command -v pandoc &>/dev/null; then
    PAN_VER=$(pandoc --version | head -1)
    echo "[OK] pandoc found: $PAN_VER"
else
    echo ""
    echo "[MISSING] pandoc not found."
    echo ""

    PANDOC_INSTALLED=0

    if command -v brew &>/dev/null; then
        # macOS: brew does not need sudo
        echo "  Running: brew install pandoc"
        brew install pandoc && PANDOC_INSTALLED=1

    elif command -v apt-get &>/dev/null || command -v dnf &>/dev/null; then
        # Determine the install command
        if command -v apt-get &>/dev/null; then
            INSTALL_CMD="sudo apt-get install -y pandoc"
            MGR="apt"
        else
            INSTALL_CMD="sudo dnf install -y pandoc"
            MGR="dnf"
        fi

        # Detect whether we are running interactively (stdin is a terminal).
        # If not interactive (e.g. called from an AI tool), we cannot read a
        # password — print the [SUDO NEEDED] marker and stop. The caller must
        # ask the user to run the command themselves.
        if [ ! -t 0 ]; then
            echo "[SUDO NEEDED] pandoc must be installed with sudo, but this"
            echo "  script is running non-interactively and cannot prompt for"
            echo "  a password."
            echo ""
            echo "  >>> Please run the following command yourself in a terminal:"
            echo "      ${INSTALL_CMD}"
            echo ""
            echo "  After it completes, re-run: bash scripts/check_env.sh"
            MISSING=1
        else
            echo "  The following command requires your sudo password:"
            echo "    ${INSTALL_CMD}"
            echo "  sudo is used ONLY for this package install — nothing else."
            read -r -p "  Proceed? [y/N] " CONFIRM
            if [[ "$CONFIRM" =~ ^[Yy]$ ]]; then
                read -r -s -p "  sudo password: " SUDOPW
                echo ""
                if printf '%s\n' "$SUDOPW" | sudo -S bash -c "$INSTALL_CMD" 2>&1; then
                    echo "[OK] pandoc installed via ${MGR}."
                    PANDOC_INSTALLED=1
                else
                    echo "[ERROR] sudo install failed."
                fi
                unset SUDOPW
            else
                echo "[SKIP] Skipped pandoc install."
            fi
        fi
    else
        echo "[ERROR] No supported package manager found (apt / dnf / brew)."
    fi

    if [ "$PANDOC_INSTALLED" -eq 0 ] && [ "$MISSING" -eq 0 ]; then
        echo ""
        echo "[INFO] pandoc was not installed automatically."
        echo "  If apt/dnf failed, search https://gitee.com for a pandoc"
        echo "  package matching your OS and paste the download URL."
        MISSING=1
    fi
fi

# ── Python packages (current user, no sudo) ────────────────────────────────────
if [ -f "$REQUIREMENTS" ]; then
    echo ""
    echo "--- Installing Python packages from requirements.txt ---"
    echo "  Source: $REQUIREMENTS"
    grep -v '^\s*#' "$REQUIREMENTS" | grep -v '^\s*$' | sed 's/^/    /'
    echo ""
    pip3 install --user -r "$REQUIREMENTS" && echo "[OK] Python packages installed."
else
    echo "[ERROR] requirements.txt not found at $REQUIREMENTS"
    MISSING=1
fi

# ── Summary ───────────────────────────────────────────────────────────────────
echo ""
if [ "$MISSING" -eq 0 ]; then
    echo "=== All checks passed. Run validate.py then build_docx.py. ==="
else
    echo "=== Some tools are missing. Fix the errors above before continuing. ==="
    exit 1
fi
