# Integer programming optimization engine for drug allocation
import pandas as pd
from typing import List, Dict, Tuple
from dataclasses import dataclass
from datetime import date

@dataclass
class AllocationRecommendation:
    from_dept: str
    to_dept: str
    drug_code: str
    batch_no: str
    quantity: int
    expiry_date: date
    reason: str

class AllocationOptimizer:
    def __init__(self):
        self.recommendations = []

    def optimize(self, inventory_df: pd.DataFrame, demand_df: pd.DataFrame) -> List[AllocationRecommendation]:
        # Simplified allocation optimization
        # Priority: use earliest expiry batches first
        # Strategy: redistribute from low-usage departments to high-usage departments
        recommendations = []

        # Sort by expiry date (earliest first)
        sorted_df = inventory_df.sort_values('days_to_expiry')

        # Get departments with excess and shortage
        dept_inventory = inventory_df.groupby('department').agg({
            'quantity': 'sum',
            'drug_code': 'count'
        }).to_dict('index')

        # Simple heuristic: redistribute near-expiry items
        for idx, row in sorted_df.iterrows():
            if row['days_to_expiry'] < 60:  # Near expiry
                # Find departments that might need this drug
                target_depts = [d for d in dept_inventory.keys() if d != row['department']]
                if target_depts:
                    target = target_depts[0]  # Simplified: just pick first
                    rec = AllocationRecommendation(
                        from_dept=row['department'],
                        to_dept=target,
                        drug_code=row['drug_code'],
                        batch_no=row['batch_no'],
                        quantity=min(row['quantity'], 50),  # Don't transfer all
                        expiry_date=row['expiry_date'],
                        reason=f'效期不足60天，建议调拨至{target}'
                    )
                    recommendations.append(rec)

        self.recommendations = recommendations
        return recommendations

    def get_waste_prediction(self, inventory_df: pd.DataFrame, threshold: int = 30) -> Dict:
        # Predict potential waste if no intervention
        risk_items = inventory_df[inventory_df['days_to_expiry'] <= threshold]
        total_value = (risk_items['quantity'] * risk_items['unit_cost']).sum()
        return {
            'at_risk_count': len(risk_items),
            'at_risk_value': total_value,
            'at_risk_quantity': risk_items['quantity'].sum()
        }