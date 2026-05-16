# Configuration loader
import yaml
from pathlib import Path
from dataclasses import dataclass
from typing import List, Optional

@dataclass
class Config:
    threshold_days: int = 30
    critical_days: int = 7
    output_format: str = 'console'
    random_seed: int = 42
    data_dir: str = 'data'
    output_dir: str = 'output'
    departments: List[str] = None

    def __post_init__(self):
        if self.departments is None:
            self.departments = ['内科', '外科', '儿科', '妇科', '急诊科', 'ICU', '肿瘤科']

def load_config(config_path: Optional[str] = None) -> Config:
    if config_path is None:
        config_path = Path('config.yaml.example')

    if not Path(config_path).exists():
        return Config()

    with open(config_path, 'r', encoding='utf-8') as f:
        data = yaml.safe_load(f) or {}

    return Config(
        threshold_days=data.get('threshold_days', 30),
        critical_days=data.get('critical_days', 7),
        output_format=data.get('output_format', 'console'),
        random_seed=data.get('random_seed', 42),
        data_dir=data.get('data_dir', 'data'),
        output_dir=data.get('output_dir', 'output'),
        departments=data.get('departments', None)
    )