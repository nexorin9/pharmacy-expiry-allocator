#!/bin/bash
cd "$(dirname "$0")/.."
PYTHONPATH=src venv/Scripts/python -m src run-analysis --input data/inventory.json --format console