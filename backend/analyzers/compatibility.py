import ast
from typing import Dict, Any, List

def check_compatibility(code_str: str) -> Dict[str, Any]:
    """
    Very lightweight static checks for potential Python compatibility issues.
    Extend this with more sophisticated rules or target env matrices.
    """
    issues: List[str] = []
    try:
        tree = ast.parse(code_str)
    except SyntaxError as e:
        return {"parse_error": str(e), "issues": ["Syntax error in code"]}

    # Example rules:
    # - bare except
    # - eval/exec usage
    # - platform-specific modules
    risky_modules = {"winreg": "Windows-only", "fcntl": "POSIX-only", "resource": "POSIX-only"}
    used_risky = []

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name in risky_modules:
                    used_risky.append(f"{alias.name} ({risky_modules[alias.name]})")
        if isinstance(node, ast.ImportFrom):
            mod = node.module or ""
            if mod in risky_modules:
                used_risky.append(f"{mod} ({risky_modules[mod]})")
        if isinstance(node, ast.ExceptHandler) and node.type is None:
            issues.append("Bare except detected. Catch specific exceptions.")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in {"eval", "exec"}:
                issues.append(f"Use of {node.func.id} is risky and often incompatible.")

    if used_risky:
        issues.append("Platform-specific modules used: " + ", ".join(used_risky))

    return {"issues": issues, "notes": "Static heuristic checks only"}
