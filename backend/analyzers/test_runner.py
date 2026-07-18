import os
import re
import tempfile
import subprocess
from typing import Dict, Any, Tuple, List
from ..llm import llm



BASIC_TEST_TEMPLATE = """\
import pytest

from snippet import *

def test_add_sample():
    assert add(1, 2) == 3

def test_divide_sample():
    assert divide(4, 2) == 2
    with pytest.raises(Exception):
        divide(1, 0)
"""

def _run(cmd: List[str], cwd: str | None = None, timeout: int = 60) -> Tuple[int, str, str]:
    proc = subprocess.Popen(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    try:
        out, err = proc.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        proc.kill()
        return 124, "", "Command timed out"
    return proc.returncode, out, err


def _llm_generate_tests(code: str) -> str | None:
    system = "You generate concise, deterministic pytest tests for given Python code."
    prompt = f"""Generate a minimal pytest file 'test_snippet.py' for the code below.
- Cover happy-path and at least one failure/edge case per function.
- Do not use network or file IO.
- Import from 'snippet.py'.
- Only output valid Python code for the test file.

Code:
"""
    return llm.complete(system, prompt, max_tokens=700)


def create_and_run_tests(code_str: str) -> Dict[str, Any]:
    with tempfile.TemporaryDirectory() as tmp:
        snippet_path = os.path.join(tmp, "snippet.py")
        with open(snippet_path, "w", encoding="utf-8") as f:
            f.write(code_str)

        test_code = _llm_generate_tests(code_str) or BASIC_TEST_TEMPLATE

        # Sanity trim
        test_code = re.sub(r"```.*?\n", "", test_code).strip()
        test_path = os.path.join(tmp, "test_snippet.py")
        with open(test_path, "w", encoding="utf-8") as f:
            f.write(test_code)

        code, out, err = _run(["pytest", "-q", "--maxfail=1", "--disable-warnings"], cwd=tmp, timeout=120)
        passed = len(re.findall(r"(\d+) passed", out)) or 0
        failed = len(re.findall(r"(\d+) failed", out)) or 0
        return {
            "generated_test": test_code,
            "pytest_exit_code": code,
            "pytest_stdout": out,
            "pytest_stderr": err,
            "summary": {"passed": passed, "failed": failed},
        }