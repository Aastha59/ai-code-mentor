import os
import subprocess
import tempfile
from typing import Dict, Any, List, Tuple
from ..llm import llm

def _run(cmd: List[str], cwd: str | None = None, timeout: int = 60) -> Tuple[int, str, str]:
    proc = subprocess.Popen(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    try:
        out, err = proc.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        proc.kill()
        return 124, "", "Command timed out"
    return proc.returncode, out, err


def auto_format(code_str: str) -> Dict[str, str]:
    # Runs black + isort in a temp file and returns formatted code
    with tempfile.TemporaryDirectory() as tmp:
        sp = os.path.join(tmp, "snippet.py")
        with open(sp, "w", encoding="utf-8") as f:
            f.write(code_str)

        _run(["isort", sp], cwd=tmp)
        _run(["black", sp, "--quiet"], cwd=tmp)

        with open(sp, "r", encoding="utf-8") as f:
            formatted = f.read()
        return {"formatted_code": formatted}


def suggest_refactor(code_str: str) -> str | None:
    system = "You are a senior engineer suggesting safe refactors to Python code."
    prompt = f"""Refactor the following Python code for:
- readability
- performance (without changing complexity)
- maintainability (type hints, docstrings)
- edge cases & errors
Return ONLY the refactored code:
"""
    return llm.complete(system, prompt, max_tokens=1200)
