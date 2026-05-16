# Data simulation module
import random
import datetime
from dataclasses import dataclass, field
from typing import List, Dict

@dataclass
class Drug:
    code: str
    name: str
    category: str  # 口服/注射/外用/冷链
    unit: str
    department: str

@dataclass
class InventoryRecord:
    drug_code: str
    batch_no: str
    expiry_date: datetime.date
    quantity: int
    unit_cost: float
    department: str
    receipt_date: datetime.date

@dataclass
class ConsumptionRecord:
    drug_code: str
    department: str
    date: datetime.date
    quantity: int

class PharmacyDataSimulator:
    def __init__(self, seed: int = 42):
        self.seed = seed
        random.seed(seed)
        self.drugs = self._init_drugs()
        self.departments = ['内科', '外科', '儿科', '妇科', '急诊科', 'ICU', '肿瘤科']

    def _init_drugs(self) -> List[Drug]:
        drugs = [
            Drug('D001', '阿莫西林胶囊', '口服', '盒', '药剂科'),
            Drug('D002', '头孢克肟分散片', '口服', '盒', '药剂科'),
            Drug('D003', '胰岛素注射液', '注射', '支', '药剂科'),
            Drug('D004', '利巴韦林注射液', '注射', '支', '药剂科'),
            Drug('D005', '左氧氟沙星片', '口服', '盒', '药剂科'),
            Drug('D006', '氯化钠注射液', '注射', '瓶', '药剂科'),
            Drug('D007', '葡萄糖注射液', '注射', '瓶', '药剂科'),
            Drug('D008', '阿奇霉素干混悬剂', '口服', '盒', '药剂科'),
            Drug('D009', '布洛芬混悬液', '口服', '瓶', '药剂科'),
            Drug('D010', '肝素钠注射液', '注射', '支', '药剂科'),
            Drug('D011', '重组人粒细胞刺激因子', '注射', '支', '药剂科'),
            Drug('D012', '奥美拉唑肠溶胶囊', '口服', '盒', '药剂科'),
            Drug('D013', '泮托拉唑钠肠溶片', '口服', '盒', '药剂科'),
            Drug('D014', '甲硝唑注射液', '注射', '瓶', '药剂科'),
            Drug('D015', '硫酸沙丁胺醇吸入气雾剂', '冷链', '支', '药剂科'),
        ]
        return drugs

    def generate_inventory(self, n_batches: int = 100) -> List[InventoryRecord]:
        records = []
        today = datetime.date.today()
        for i in range(n_batches):
            drug = random.choice(self.drugs)
            # 效期从 1 个月到 18 个月随机分布
            days_to_expiry = random.randint(30, 540)
            expiry_date = today + datetime.timedelta(days=days_to_expiry)
            quantity = random.randint(10, 500)
            receipt_date = today - datetime.timedelta(days=random.randint(0, 90))
            record = InventoryRecord(
                drug_code=drug.code,
                batch_no=f'B{i:04d}',
                expiry_date=expiry_date,
                quantity=quantity,
                unit_cost=random.uniform(5, 200),
                department=random.choice(self.departments),
                receipt_date=receipt_date
            )
            records.append(record)
        return records

    def generate_consumption(self, inventory: List[InventoryRecord], n_days: int = 90) -> List[ConsumptionRecord]:
        records = []
        today = datetime.date.today()
        for dept in self.departments:
            for _ in range(n_days):
                date = today - datetime.timedelta(days=random.randint(0, n_days))
                drug = random.choice(self.drugs)
                quantity = random.randint(1, 50)
                records.append(ConsumptionRecord(
                    drug_code=drug.code,
                    department=dept,
                    date=date,
                    quantity=quantity
                ))
        return records

    def to_dataframe(self, inventory: List[InventoryRecord]) -> 'pd.DataFrame':
        import pandas as pd
        data = [
            {
                'drug_code': r.drug_code,
                'batch_no': r.batch_no,
                'expiry_date': r.expiry_date,
                'quantity': r.quantity,
                'unit_cost': r.unit_cost,
                'department': r.department,
                'receipt_date': r.receipt_date,
                'days_to_expiry': (r.expiry_date - datetime.date.today()).days
            }
            for r in inventory
        ]
        return pd.DataFrame(data)