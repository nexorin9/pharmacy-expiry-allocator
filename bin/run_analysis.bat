@echo off
cd /d "%~dp0.."
PYTHONPATH=src venv\Scripts\python -m src run-analysis --input data/inventory.json --format console