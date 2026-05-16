import pytest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from optimizer import AllocationOptimizer
import pandas as pd

def test_optimize_returns_list():
    opt = AllocationOptimizer()
    df = pd.DataFrame({
        'drug_code': ['D001', 'D002'],
        'batch_no': ['B001', 'B002'],
        'days_to_expiry': [20, 50],
        'quantity': [100, 100],
        'unit_cost': [10, 10],
        'department': ['内科', '外科'],
        'expiry_date': ['2026-06-01', '2026-07-01']
    })
    recs = opt.optimize(df, None)
    assert isinstance(recs, list)

def test_waste_prediction_fields():
    opt = AllocationOptimizer()
    df = pd.DataFrame({
        'drug_code': ['D001'],
        'batch_no': ['B001'],
        'days_to_expiry': [20],
        'quantity': [100],
        'unit_cost': [10],
        'department': ['内科'],
        'expiry_date': ['2026-06-01']
    })
    waste = opt.get_waste_prediction(df, threshold=30)
    assert 'at_risk_count' in waste
    assert 'at_risk_value' in waste
    assert 'at_risk_quantity' in waste