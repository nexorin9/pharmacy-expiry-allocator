#!/bin/bash
set -e
cd "$(dirname "$0")/.."
echo '生成演示数据...'
PYTHONPATH=src venv/Scripts/python -m src generate-data --output data/demo_inventory.json --seed 2024
echo '运行分析...'
PYTHONPATH=src venv/Scripts/python -m src run-analysis --input data/demo_inventory.json --output output/demo_report.html --format html
echo '演示报告已生成: output/demo_report.html'