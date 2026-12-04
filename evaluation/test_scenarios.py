"""Carga de escenarios reproducibles desde la única fuente JSON."""
import json
from pathlib import Path
from core.warehouse import Warehouse


def sample_scenarios():
    path = Path(__file__).resolve().parents[1] / 'data' / 'scenarios.json'
    data = json.loads(path.read_text(encoding='utf-8'))
    return {item['name']: Warehouse.from_grid(item['grid']) for item in data['scenarios']}
