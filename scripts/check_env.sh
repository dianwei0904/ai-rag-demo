#!/usr/bin/env bash

set -euo pipefail

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PYTHON_PATH="${PROJECT_ROOT}/.venv/bin/python"

echo "========================================"
echo "AI RAG Demo - Environment Check"
echo "========================================"

if [[ ! -x "${PYTHON_PATH}" ]]; then
    echo "ERROR: 找不到專案虛擬環境："
    echo "${PYTHON_PATH}"
    echo
    echo "請先執行："
    echo "uv venv --python 3.12 .venv"
    exit 1
fi

echo "Project root:"
echo "${PROJECT_ROOT}"
echo

echo "Python executable:"
"${PYTHON_PATH}" -c "import sys; print(sys.executable)"
echo

echo "Python version:"
"${PYTHON_PATH}" --version
echo

echo "Dependency import check:"
"${PYTHON_PATH}" -c "
import fastapi
import httpx
import pydantic
import pytest
import sentence_transformers
import uvicorn

print('All required packages imported successfully.')
"

echo
echo "Environment check passed."