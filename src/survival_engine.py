# Survival analysis engine for drug expiry prediction
import pandas as pd
import numpy as np
from datetime import date, timedelta
from typing import List, Dict, Tuple

class SurvivalEngine:
    def __init__(self):
        self.survival_functions = {}
        self.median_times = {}

    def fit(self, df: pd.DataFrame):
        # Build survival curves from historical consumption data
        # For each drug, estimate survival distribution
        drug_groups = df.groupby('drug_code')
        for drug_code, group in drug_groups:
            # Use expiry dates as survival times
            survival_times = group['days_to_expiry'].dropna().values
            if len(survival_times) > 0:
                self._estimate_survival(drug_code, survival_times)

    def _estimate_survival(self, drug_code: str, times: np.ndarray):
        # Kaplan-Meier estimation (simplified)
        sorted_times = np.sort(times)
        n = len(sorted_times)
        # Simplified: use median as key metric
        self.median_times[drug_code] = np.median(sorted_times)
        # Store as survival function approximation
        self.survival_functions[drug_code] = {
            'times': sorted_times,
            'n': n,
            'median': np.median(sorted_times),
            'q25': np.percentile(sorted_times, 25),
            'q75': np.percentile(sorted_times, 75)
        }

    def predict_priority(self, df: pd.DataFrame) -> pd.DataFrame:
        # For each batch, compute priority score
        # Lower days_to_expiry -> higher priority (use sooner)
        # Also consider consumption rate and demand urgency
        result = df.copy()
        result['priority_score'] = self._compute_priority(df)
        return result.sort_values('priority_score', ascending=False)

    def _compute_priority(self, df: pd.DataFrame) -> pd.Series:
        # Priority: lower days_to_expiry = higher priority
        # Add some randomization to avoid all same priority
        days = df['days_to_expiry'].fillna(365)
        base_priority = 1000 - days  # higher is more urgent
        return base_priority + np.random.uniform(0, 10, len(df))

    def get_expiry_risk(self, df: pd.DataFrame, threshold: int = 30) -> pd.DataFrame:
        risk_df = df.copy()
        risk_df['risk_level'] = 'normal'
        risk_df.loc[risk_df['days_to_expiry'] <= 7, 'risk_level'] = 'critical'
        risk_df.loc[(risk_df['days_to_expiry'] > 7) & (risk_df['days_to_expiry'] <= threshold), 'risk_level'] = 'warning'
        return risk_df

    def get_survival_stats(self, drug_code: str) -> Dict:
        if drug_code not in self.survival_functions:
            return {'median': None, 'q25': None, 'q75': None}
        return self.survival_functions[drug_code]