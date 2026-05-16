import pytest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from survival_engine import SurvivalEngine
import pandas as pd

def test_fit_execution():
    engine = SurvivalEngine()
    df = pd.DataFrame({
        'drug_code': ['D001', 'D002', 'D001'],
        'days_to_expiry': [30, 60, 90],
        'quantity': [10, 20, 30]
    })
    engine.fit(df)
    assert True  # No exception

def test_expiry_risk_classification():
    engine = SurvivalEngine()
    df = pd.DataFrame({
        'drug_code': ['D001'] * 5,
        'days_to_expiry': [5, 15, 45, 90, 180],
        'quantity': [10] * 5
    })
    risk_df = engine.get_expiry_risk(df, threshold=30)
    assert 'risk_level' in risk_df.columns
    assert risk_df[risk_df['days_to_expiry'] <= 7]['risk_level'].iloc[0] == 'critical'
    assert risk_df[risk_df['days_to_expiry'] == 15]['risk_level'].iloc[0] == 'warning'