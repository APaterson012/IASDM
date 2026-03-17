import json
import yaml
from datetime import datetime
from pathlib import Path

def load_yaml(path):
    with open(path) as f:
        return yaml.safe_load(f)

def now():
    return datetime.utcnow().isoformat()

def write_json(path, data):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w") as f:
        json.dump(data, f, indent=2)

def read_json(path):
    with open(path) as f:
        return json.load(f)