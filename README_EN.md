# Pharmacy Expiry Allocation Optimizer

## Project Overview

The Pharmacy Expiry Allocation Optimizer helps hospital pharmacies reduce drug expiration and waste. It uses survival analysis to predict optimal usage order for each batch and integer programming to generate cross-department allocation plans, outputting allocation recommendations and expiration warning dashboards.

### Core Features

- **Survival Analysis Engine**: Uses Kaplan-Meier method to estimate drug expiry distributions and predict priority usage order
- **Allocation Optimization Engine**: Uses integer programming (PuLP) to solve optimal cross-department allocation plans
- **CLI Color Reports**: Uses Rich library to generate colorful terminal reports with intuitive risk and allocation recommendations
- **HTML Visualization**: Generates interactive web reports with charts and filters

### Use Cases

- Pharmacy directors viewing batches that need priority usage soon
- Finance department analyzing drug waste risk and costs
- Hospital leadership monitoring overall drug expiry health status

## Tech Stack

- Python 3.10+ (core engine)
- lifelines (survival analysis)
- PuLP (integer programming)
- pandas (data processing)
- Rich (CLI color output)
- Chart.js (HTML visualization)

## Installation

```bash
# Clone the repository
git clone <repository-url>
cd pharmacy-expiry-allocator

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/macOS
# or
venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt
```

## Usage

### Generate Simulated Data

```bash
python -m src generate-data --output data/inventory.json --seed 42
```

### Run Analysis (CLI Report)

```bash
python -m src run-analysis --input data/inventory.json --format console
```

### Run Analysis (HTML Report)

```bash
python -m src run-analysis --input data/inventory.json --output output/report.html --format html
```

### Using Configuration File

```bash
cp config.yaml.example config.yaml
# Edit config.yaml
python -m src run-analysis --config config.yaml --format console
```

## Configuration

| Parameter | Description | Default |
|------|------|--------|
| threshold_days | Warning threshold (days) | 30 |
| critical_days | Critical threshold (days) | 7 |
| output_format | Output format | console |
| random_seed | Random seed | 42 |

## Example Output

### CLI Report

```
=== Pharmacy Expiry Allocation Optimization Report ===

Expiry Warning Overview:
[Critical (3 batches)]  [Warning (12 batches)]  [Normal (85 batches)]

Waste Risk Prediction:
Near-expiry quantity: 15 batches
Near-expiry value: ¥4,523.50
Near-expiry total: 1,250 units
```

### HTML Report

Includes expiry distribution histogram, department inventory heatmap, allocation recommendations table, and more.

## Project Structure

```
pharmacy-expiry-allocator/
├── src/
│   ├── __init__.py
│   ├── __main__.py
│   ├── cli.py              # CLI entry point
│   ├── config.py           # Configuration loading
│   ├── data_simulator.py   # Data simulation
│   ├── survival_engine.py  # Survival analysis
│   ├── optimizer.py        # Allocation optimization
│   ├── reporter.py         # CLI reporting
│   └── visualizer.py       # HTML visualization
├── tests/
│   ├── test_data_simulator.py
│   ├── test_survival_engine.py
│   ├── test_optimizer.py
│   └── test_integration.py
├── data/
│   └── inventory_sample.json
├── bin/
│   ├── run_analysis.sh
│   └── run_analysis.bat
├── requirements.txt
├── config.yaml.example
└── README.md
```

## Contributing

Issues and Pull Requests are welcome!

---

## Support the Author

If you find this project helpful, feel free to buy me a coffee! ☕

![Buy Me a Coffee](buymeacoffee.png)

**Buy me a coffee (crypto)**

| Chain | Address |
|-------|---------|
| BTC | `bc1qc0f5tv577z7yt59tw8sqaq3tey98xehy32frzd` |
| ETH / USDT | `0x3b7b6c47491e4778157f0756102f134d05070704` |
| SOL | `6Xuk373zc6x6XWcAAuqvbWW92zabJdCmN3CSwpsVM6sd` |
