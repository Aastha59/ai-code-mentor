import os
from typing import Optional

def read_file(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def is_python_file(path: str) -> bool:
    return os.path.isfile(path) and path.endswith(".py")

def ensure_exists(path: str):
    os.makedirs(os.path.dirname(path), exist_ok=True)
