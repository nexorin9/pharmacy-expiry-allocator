# CLI colorful report generator using Rich
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text
from rich import box
from typing import List, Dict
import pandas as pd

class CLIReporter:
    def __init__(self):
        self.console = Console()

    def print_expiry_overview(self, risk_df: pd.DataFrame):
        counts = risk_df['risk_level'].value_counts()
        critical = counts.get('critical', 0)
        warning = counts.get('warning', 0)
        normal = counts.get('normal', 0)

        self.console.print(Panel(
            f'[bold red]紧急 ({critical} 批次)[/bold red]  [yellow]预警 ({warning} 批次)[/yellow]  [green]正常 ({normal} 批次)[/green]',
            title='效期预警概览',
            box=box.ROUNDED
        ))

    def print_risk_table(self, risk_df: pd.DataFrame):
        table = Table(title='效期风险明细', box=box.SIMPLE)
        table.add_column('药品编码', style='cyan')
        table.add_column('批号', style='cyan')
        table.add_column('科室', style='magenta')
        table.add_column('剩余天数', style='yellow')
        table.add_column('数量', style='white')
        table.add_column('风险等级', style='bold')

        risk_items = risk_df[risk_df['risk_level'] != 'normal'].sort_values('days_to_expiry')
        for _, row in risk_items.head(20).iterrows():
            risk_color = 'red' if row['risk_level'] == 'critical' else 'yellow'
            table.add_row(
                row['drug_code'],
                row['batch_no'],
                row['department'],
                str(row['days_to_expiry']),
                str(row['quantity']),
                f'[{risk_color}]{row["risk_level"]}[/{risk_color}]'
            )
        self.console.print(table)

    def print_allocation_table(self, recommendations: List):
        if not recommendations:
            self.console.print('[yellow]暂无调拨建议[/yellow]')
            return

        table = Table(title='调拨建议清单', box=box.SIMPLE)
        table.add_column('来源科室', style='cyan')
        table.add_column('目标科室', style='magenta')
        table.add_column('药品', style='white')
        table.add_column('批号', style='cyan')
        table.add_column('数量', style='yellow')
        table.add_column('效期', style='red')
        table.add_column('原因', style='dim')

        for rec in recommendations:
            table.add_row(
                rec.from_dept,
                rec.to_dept,
                rec.drug_code,
                rec.batch_no,
                str(rec.quantity),
                str(rec.expiry_date),
                rec.reason
            )
        self.console.print(table)

    def print_waste_prediction(self, waste_info: Dict):
        self.console.print(Panel(
            f'[bold]濒临报废数量:[/bold] {waste_info["at_risk_count"]} 批次\n'
            f'[bold]濒临报废价值:[/bold] ¥{waste_info["at_risk_value"]:.2f}\n'
            f'[bold]濒临报废总量:[/bold] {waste_info["at_risk_quantity"]} 单位',
            title='报废风险预测',
            box=box.ROUNDED
        ))

    def print_dept_summary(self, inventory_df: pd.DataFrame):
        dept_summary = inventory_df.groupby('department').agg({
            'quantity': 'sum',
            'drug_code': 'nunique',
            'days_to_expiry': 'mean'
        }).round(1)
        dept_summary.columns = ['总数量', '药品种类', '平均剩余天数']

        table = Table(title='科室库存汇总', box=box.SIMPLE)
        table.add_column('科室', style='cyan')
        table.add_column('总数量', style='white')
        table.add_column('药品种类', style='yellow')
        table.add_column('平均剩余天数', style='magenta')

        for dept, row in dept_summary.iterrows():
            avg_days = row['平均剩余天数']
            days_color = 'green' if avg_days > 60 else 'yellow' if avg_days > 30 else 'red'
            table.add_row(
                dept,
                str(int(row['总数量'])),
                str(int(row['药品种类'])),
                f'[{days_color}]{avg_days}[/{days_color}]'
            )
        self.console.print(table)

    def print_full_report(self, risk_df: pd.DataFrame, recommendations: List, waste_info: Dict, inventory_df: pd.DataFrame):
        self.console.print('[bold blue]=== 药品效期调拨优化报告 ===[/bold blue]')
        self.print_expiry_overview(risk_df)
        self.print_waste_prediction(waste_info)
        self.print_dept_summary(inventory_df)
        self.print_risk_table(risk_df)
        self.print_allocation_table(recommendations)