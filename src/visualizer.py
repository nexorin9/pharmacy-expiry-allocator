# Web visualization module - generates HTML reports
import pandas as pd
from typing import List, Dict
from datetime import date
from pathlib import Path

HTML_TEMPLATE = '''<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>药品效期调拨优化报告</title>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <style>
        body {{ font-family: "Microsoft YaHei", Arial, sans-serif; margin: 20px; background: #f5f5f5; }}
        .header {{ background: #2c3e50; color: white; padding: 20px; border-radius: 8px; margin-bottom: 20px; }}
        .card {{ background: white; border-radius: 8px; padding: 20px; margin-bottom: 20px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }}
        .warning {{ border-left: 4px solid #e74c3c; }}
        .caution {{ border-left: 4px solid #f39c12; }}
        .normal {{ border-left: 4px solid #27ae60; }}
        table {{ width: 100%; border-collapse: collapse; }}
        th {{ background: #34495e; color: white; padding: 10px; text-align: left; }}
        td {{ padding: 8px; border-bottom: 1px solid #ecf0f1; }}
        tr:hover {{ background: #f8f9fa; }}
        .risk-critical {{ color: #e74c3c; font-weight: bold; }}
        .risk-warning {{ color: #f39c12; font-weight: bold; }}
        .risk-normal {{ color: #27ae60; }}
        .chart-container {{ max-width: 600px; margin: 20px auto; }}
    </style>
</head>
<body>
    <div class="header">
        <h1>药品效期调拨优化报告</h1>
        <p>生成时间: {timestamp}</p>
    </div>

    <div class="card">
        <h2>效期风险概览</h2>
        <div style="display: flex; gap: 20px;">
            <div class="warning" style="padding: 15px; flex: 1;">
                <h3 style="color: #e74c3c;">{critical_count} 紧急批次</h3>
                <p>效期 ≤ 7 天</p>
            </div>
            <div class="caution" style="padding: 15px; flex: 1;">
                <h3 style="color: #f39c12;">{warning_count} 预警批次</h3>
                <p>效期 ≤ 30 天</p>
            </div>
            <div class="normal" style="padding: 15px; flex: 1;">
                <h3 style="color: #27ae60;">{normal_count} 正常批次</h3>
                <p>效期 > 30 天</p>
            </div>
        </div>
    </div>

    <div class="card">
        <h2>报废风险预测</h2>
        <p>濒临报废价值: <strong>¥{at_risk_value:.2f}</strong></p>
        <p>濒临报废数量: <strong>{at_risk_count} 批次</strong></p>
        <div class="chart-container">
            <canvas id="riskChart"></canvas>
        </div>
    </div>

    <div class="card">
        <h2>调拨建议</h2>
        <table>
            <thead>
                <tr>
                    <th>来源科室</th>
                    <th>目标科室</th>
                    <th>药品</th>
                    <th>批号</th>
                    <th>数量</th>
                    <th>效期</th>
                    <th>原因</th>
                </tr>
            </thead>
            <tbody>
                {allocation_rows}
            </tbody>
        </table>
    </div>

    <div class="card">
        <h2>科室库存汇总</h2>
        <div class="chart-container">
            <canvas id="deptChart"></canvas>
        </div>
    </div>

    <script>
        new Chart(document.getElementById('riskChart'), {{
            type: 'doughnut',
            data: {{
                labels: ['紧急', '预警', '正常'],
                datasets: [{{ data: [{critical_count}, {warning_count}, {normal_count}], backgroundColor: ['#e74c3c', '#f39c12', '#27ae60'] }}]
            }}
        }});
    </script>
</body>
</html>
'''

class HTMLVisualizer:
    def __init__(self):
        pass

    def generate_report(self, inventory_df: pd.DataFrame, recommendations: List, waste_info: Dict, output_path: str):
        risk_counts = inventory_df['risk_level'].value_counts() if 'risk_level' in inventory_df.columns else {'critical': 0, 'warning': 0, 'normal': len(inventory_df)}
        critical_count = risk_counts.get('critical', 0)
        warning_count = risk_counts.get('warning', 0)
        normal_count = risk_counts.get('normal', 0)

        allocation_rows = ''
        for rec in recommendations:
            allocation_rows += f'''<tr>
                <td>{rec.from_dept}</td>
                <td>{rec.to_dept}</td>
                <td>{rec.drug_code}</td>
                <td>{rec.batch_no}</td>
                <td>{rec.quantity}</td>
                <td>{rec.expiry_date}</td>
                <td>{rec.reason}</td>
            </tr>'''

        html = HTML_TEMPLATE.format(
            timestamp=date.today().isoformat(),
            critical_count=critical_count,
            warning_count=warning_count,
            normal_count=normal_count,
            at_risk_value=waste_info.get('at_risk_value', 0),
            at_risk_count=waste_info.get('at_risk_count', 0),
            allocation_rows=allocation_rows or '<tr><td colspan="7">暂无调拨建议</td></tr>'
        )

        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html)

    def generate_dept_chart(self, inventory_df: pd.DataFrame, output_path: str):
        dept_summary = inventory_df.groupby('department')['quantity'].sum()
        labels = dept_summary.index.tolist()
        values = dept_summary.values.tolist()
        # Simple bar chart as HTML table
        html = f'''<!DOCTYPE html>
<html><head><title>科室库存</title>
<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
</head>
<body>
<h1>科室库存汇总</h1>
<div style="max-width: 800px;">
<canvas id="deptChart"></canvas>
</div>
<script>
new Chart(document.getElementById('deptChart'), {{
    type: 'bar',
    data: {{
        labels: {labels},
        datasets: [{{ label: '库存数量', data: {values}, backgroundColor: '#3498db' }}]
    }}
}});
</script>
</body></html>'''
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html)