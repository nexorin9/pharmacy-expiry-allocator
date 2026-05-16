import pytest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from data_simulator import PharmacyDataSimulator, Drug, InventoryRecord

def test_generate_inventory_count():
    sim = PharmacyDataSimulator(seed=42)
    inventory = sim.generate_inventory(n_batches=50)
    assert len(inventory) == 50

def test_generate_inventory_fields():
    sim = PharmacyDataSimulator(seed=42)
    inventory = sim.generate_inventory(n_batches=10)
    for r in inventory:
        assert r.drug_code.startswith('D')
        assert r.batch_no.startswith('B')
        assert r.quantity > 0
        assert r.unit_cost >= 0

def test_drug_codes_valid():
    sim = PharmacyDataSimulator(seed=42)
    valid_codes = {d.code for d in sim.drugs}
    inventory = sim.generate_inventory(n_batches=20)
    for r in inventory:
        assert r.drug_code in valid_codes

def test_expiry_date_in_future():
    import datetime
    sim = PharmacyDataSimulator(seed=42)
    inventory = sim.generate_inventory(n_batches=20)
    today = datetime.date.today()
    for r in inventory:
        assert r.expiry_date > today