#!/usr/bin/env bash
# Personal Expense Tracker - setup + run (Linux/macOS)
set -e
cd "$(dirname "$0")"
[ -d venv ] || python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
python app.py "$@"
