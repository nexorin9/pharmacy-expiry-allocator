# 药品效期调拨优化系统

## 项目介绍

药品效期调拨优化系统（Pharmacy Expiry Allocation Optimizer）旨在帮助医院药房降低药品过期报废率。通过生存分析预测各批次的最优使用顺序，用整数规划求解跨科室调拨方案，输出调拨建议清单和报废预警仪表盘。

### 核心功能

- **生存分析引擎**：用 Kaplan-Meier 方法估计药品效期分布，预测优先使用顺序
- **调拨优化引擎**：用整数规划（PuLP）求解跨科室最优调拨方案
- **CLI 彩色报告**：用 Rich 库生成终端彩色报告，直观展示风险和调拨建议
- **HTML 可视化**：生成可交互的 Web 报告，包含图表和筛选器

### 适用场景

- 药剂科主任查看近期需要优先使用的药品批次
- 财务科分析药品报废风险和成本
- 院长办监控全院药品效期健康度

## 技术栈

- Python 3.10+（核心引擎）
- lifelines（生存分析）
- PuLP（整数规划）
- pandas（数据处理）
- Rich（CLI 彩色输出）
- Chart.js（HTML 可视化）

## 安装

```bash
# 克隆仓库
git clone <repository-url>
cd pharmacy-expiry-allocator

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Linux/macOS
# or
venv\Scripts\activate  # Windows

# 安装依赖
pip install -r requirements.txt
```

## 使用方法

### 生成模拟数据

```bash
python -m src generate-data --output data/inventory.json --seed 42
```

### 运行分析（CLI 报告）

```bash
python -m src run-analysis --input data/inventory.json --format console
```

### 运行分析（HTML 报告）

```bash
python -m src run-analysis --input data/inventory.json --output output/report.html --format html
```

### 使用配置文件

```bash
cp config.yaml.example config.yaml
# 编辑 config.yaml
python -m src run-analysis --config config.yaml --format console
```

## 配置说明

| 参数 | 说明 | 默认值 |
|------|------|--------|
| threshold_days | 预警阈值（天） | 30 |
| critical_days | 紧急阈值（天） | 7 |
| output_format | 输出格式 | console |
| random_seed | 随机种子 | 42 |

## 输出示例

### CLI 报告

```
=== 药品效期调拨优化报告 ===

效期预警概览:
[紧急 (3 批次)]  [预警 (12 批次)]  [正常 (85 批次)]

报废风险预测:
濒临报废数量: 15 批次
濒临报废价值: ¥4,523.50
濒临报废总量: 1,250 单位
```

### HTML 报告

包含效期分布直方图、科室库存热力图、调拨建议表格等。

## 项目结构

```
pharmacy-expiry-allocator/
├── src/
│   ├── __init__.py
│   ├── __main__.py
│   ├── cli.py              # CLI 入口
│   ├── config.py           # 配置加载
│   ├── data_simulator.py   # 数据模拟
│   ├── survival_engine.py  # 生存分析
│   ├── optimizer.py        # 调拨优化
│   ├── reporter.py         # CLI 报告
│   └── visualizer.py       # HTML 可视化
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

## 贡献

欢迎提交 Issue 和 Pull Request！

---

## 支持作者

如果您觉得这个项目对您有帮助，欢迎打赏支持！
Wechat:gdgdmp
![Buy Me a Coffee](buymeacoffee.png)

**Buy me a coffee (crypto)**

| 币种 | 地址 |
|------|------|
| BTC | `bc1qc0f5tv577z7yt59tw8sqaq3tey98xehy32frzd` |
| ETH / USDT | `0x3b7b6c47491e4778157f0756102f134d05070704` |
| SOL | `6Xuk373zc6x6XWcAAuqvbWW92zabJdCmN3CSwpsVM6sd` |