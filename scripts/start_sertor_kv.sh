#!/bin/bash
# SERTOR_kV launcher for macOS and Linux

set -e

# Resolve repository root (one level up from scripts/)
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
REPO_ROOT="$(dirname "$SCRIPT_DIR")"

echo ""
echo " ============================================================"
echo "  SERTOR_kV"
echo "  Skin Evaluation tool for RadioTherapy"
echo "  kV Bilingual Edition (ES + EN)"
echo " ============================================================"
echo ""
echo "  Optional AI module:"
echo "    export ANTHROPIC_API_KEY=sk-ant-...   (Claude)"
echo "    export OPENAI_API_KEY=sk-...          (OpenAI)"
echo ""
echo "  Starting local server on http://localhost:8001"
echo "  Press Ctrl-C to stop."
echo ""

cd "$REPO_ROOT"

# Try python3, fall back to python
if command -v python3 &> /dev/null; then
    python3 src/server.py "$@"
elif command -v python &> /dev/null; then
    python src/server.py "$@"
else
    echo "ERROR: Python 3.7+ is required but was not found in PATH." >&2
    exit 1
fi
