import json
import os
import subprocess
import tempfile
import sys
from typing import Dict, Any, List, Tuple


def _run(cmd: List[str], cwd: str | None = None, timeout: int = 60) -> Tuple[int, str, str]:
    proc = subprocess.Popen(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    try:
        out, err = proc.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        proc.kill()
        return 124, "", "Command timed out"
    return proc.returncode, out, err


def run_flake8(target_path: str) -> Dict[str, Any]:
    code, out, err = _run([sys.executable, "-m", "flake8", "--format=json", target_path])
    try:
        data = json.loads(out or "{}")
    except json.JSONDecodeError:
        data = {}
    count = sum(len(v) for v in data.values())
    return {
        "tool": "flake8",
        "issues": data,
        "issue_count": count,
        "stdout": out,
        "stderr": err,
        "exit_code": code,
    }


def run_radon_complexity(target_path: str) -> Dict[str, Any]:
    code, out, err = _run([sys.executable, "-m", "radon", "cc", "-j", target_path])
    try:
        data = json.loads(out or "{}")
    except json.JSONDecodeError:
        data = {}
    # avg complexity: lower is better
    all_cc = []
    for file_items in data.values():
        for item in file_items:
            all_cc.append(item.get("complexity", 0))
    avg_cc = sum(all_cc) / len(all_cc) if all_cc else 0.0
    return {
        "tool": "radon-cc",
        "details": data,
        "average_complexity": avg_cc,
        "stdout": out,
        "stderr": err,
        "exit_code": code,
    }


def run_radon_mi(target_path: str) -> Dict[str, Any]:
    code, out, err = _run([sys.executable, "-m", "radon", "mi", "-j", target_path])
    try:
        data = json.loads(out or "{}")
    except json.JSONDecodeError:
        data = {}
    # avg MI: higher is better (0-100)
    values = []
    for _, arr in data.items():
        for entry in arr:
            values.append(entry.get("mi", 0))
    avg_mi = sum(values) / len(values) if values else 100.0
    return {
        "tool": "radon-mi",
        "details": data,
        "average_mi": avg_mi,
        "stdout": out,
        "stderr": err,
        "exit_code": code,
    }


def run_bandit(target_path: str) -> Dict[str, Any]:
    # bandit uses -r for recursive, -f json for machine output
    code, out, err = _run([sys.executable, "-m", "bandit", "-r", target_path, "-f", "json", "-q"])
    try:
        data = json.loads(out or "{}")
    except json.JSONDecodeError:
        data = {}
    issues = data.get("results", [])
    return {
        "tool": "bandit",
        "issue_count": len(issues),
        "issues": issues,
        "stdout": out,
        "stderr": err,
        "exit_code": code,
    }


def analyze_code_str(code_str: str) -> Dict[str, Any]:
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "snippet.py")
        with open(path, "w", encoding="utf-8") as f:
            f.write(code_str)
        flake = run_flake8(path)
        cc = run_radon_complexity(path)
        mi = run_radon_mi(path)
        bandit = run_bandit(path)
        return {"flake8": flake, "radon_cc": cc, "radon_mi": mi, "bandit": bandit}
