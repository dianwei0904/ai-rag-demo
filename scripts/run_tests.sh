#!/usr/bin/env bash

set -euo pipefail

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PYTHON_PATH="${PROJECT_ROOT}/.venv/bin/python"

if [[ ! -x "${PYTHON_PATH}" ]]; then
    echo "ERROR: 找不到專案虛擬環境："
    echo "${PYTHON_PATH}"
    echo
    echo "請先執行 scripts/check_env.sh 檢查環境。"
    exit 1
fi

cd "${PROJECT_ROOT}"

echo "========================================"
echo "AI RAG Demo - Full Test Suite"
echo "========================================"

"${PYTHON_PATH}" -m pytest -v