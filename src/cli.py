# CLI entry point using Click
import click
import json
from pathlib import Path
from datetime import date

from data_simulator import PharmacyDataSimulator
from survival_engine import SurvivalEngine
from optimizer import AllocationOptimizer
from reporter import CLIReporter
from visualizer import HTMLVisualizer
from config import load_config

@click.group()
def cli():
    """药品效期调拨优化系统 - CLI"""
    pass

@cli.command()
@click.option('--output', '-o', default='data/inventory.json', help='Output file path')
@click.option('--seed', '-s', default=42, help='Random seed')
@click.option('--config', '-c', default=None, help='Config file path')
def generate_data(output, seed, config):
    """生成模拟药品库存数据"""
    cfg = load_config(config) if config else None
    seed = cfg.random_seed if cfg else seed

    click.echo('正在生成模拟数据...')
    simulator = PharmacyDataSimulator(seed=seed)
    inventory = simulator.generate_inventory(n_batches=100)
    consumption = simulator.generate_consumption(inventory, n_days=90)

    data = {
        'inventory': [
            {
                'drug_code': r.drug_code,
                'batch_no': r.batch_no,
                'expiry_date': r.expiry_date.isoformat(),
                'quantity': r.quantity,
                'unit_cost': r.unit_cost,
                'department': r.department,
                'receipt_date': r.receipt_date.isoformat(),
                'days_to_expiry': (r.expiry_date - date.today()).days
            }
            for r in inventory
        ]
    }

    Path(output).parent.mkdir(parents=True, exist_ok=True)
    with open(output, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    click.echo(f'数据已保存到 {output}')

@cli.command()
@click.option('--input', '-i', default='data/inventory.json', help='Input data file')
@click.option('--output', '-o', default='output/report.html', help='Output report path')
@click.option('--format', '-f', type=click.Choice(['html', 'console']), default='console', help='Output format')
@click.option('--config', '-c', default=None, help='Config file path')
def run_analysis(input, output, format, config):
    """运行效期分析和调拨优化"""
    cfg = load_config(config) if config else None
    threshold = cfg.threshold_days if cfg else 30

    click.echo('正在加载数据...')
    with open(input, 'r', encoding='utf-8') as f:
        data = json.load(f)

    import pandas as pd
    df = pd.DataFrame(data['inventory'])
    df['expiry_date'] = pd.to_datetime(df['expiry_date']).dt.date
    df['receipt_date'] = pd.to_datetime(df['receipt_date']).dt.date

    click.echo('正在计算风险等级...')
    engine = SurvivalEngine()
    engine.fit(df)
    risk_df = engine.get_expiry_risk(df, threshold=threshold)

    click.echo('正在生成调拨建议...')
    optimizer = AllocationOptimizer()
    recommendations = optimizer.optimize(risk_df, None)

    click.echo('正在预测报废风险...')
    waste_info = optimizer.get_waste_prediction(risk_df, threshold=threshold)

    if format == 'console':
        reporter = CLIReporter()
        reporter.print_full_report(risk_df, recommendations, waste_info, df)
    else:
        click.echo('正在生成HTML报告...')
        visualizer = HTMLVisualizer()
        Path(output).parent.mkdir(parents=True, exist_ok=True)
        visualizer.generate_report(risk_df, recommendations, waste_info, output)
        click.echo(f'报告已保存到 {output}')

@cli.command()
def version():
    """显示版本信息"""
    click.echo('药品效期调拨优化系统 v1.0.0')

if __name__ == '__main__':
    cli()