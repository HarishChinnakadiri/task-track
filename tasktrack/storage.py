import json
import os

from .models import Task

DEFAULT_PATH = os.path.join(os.path.expanduser("~"), ".tasktrack", "tasks.json")


def load_tasks(path=DEFAULT_PATH):
    if not os.path.exists(path):
        return []
    with open(path) as f:
        return [Task.from_dict(d) for d in json.load(f)]


def save_tasks(tasks, path=DEFAULT_PATH):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump([t.to_dict() for t in tasks], f, indent=2)
