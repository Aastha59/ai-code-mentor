# from typing import Dict, Any

# def score_report(analysis: Dict[str, Any], tests: Dict[str, Any]) -> Dict[str, Any]:
#     """
#     Produce a 0-10 overall score based on weighted categories:
#     - Style (flake8): 20%
#     - Complexity (radon CC): 20%
#     - Maintainability Index (radon MI): 20%
#     - Security (bandit): 20%
#     - Tests (pytest pass ratio): 20%
#     """

#     # Style: fewer issues = better
#     flake_issues = analysis["flake8"]["issue_count"]
#     style_score = max(0.0, 10.0 - min(flake_issues, 10))  # clamp
#     style_weight = 0.20

#     # Complexity: lower avg complexity is better; map 1..10 to higher score
#     avg_cc = analysis["radon_cc"]["average_complexity"]
#     if avg_cc <= 5:
#         cc_score = 10.0
#     elif avg_cc <= 10:
#         cc_score = 7.5
#     elif avg_cc <= 20:
#         cc_score = 5.0
#     else:
#         cc_score = 2.0
#     cc_weight = 0.20

#     # Maintainability: 0-100; we map to 0-10
#     avg_mi = analysis["radon_mi"]["average_mi"]
#     mi_score = max(0.0, min(10.0, (avg_mi / 10.0)))
#     mi_weight = 0.20

#     # Security: fewer bandit issues = higher score
#     bandit_issues = analysis["bandit"]["issue_count"]
#     if bandit_issues == 0:
#         sec_score = 10.0
#     elif bandit_issues <= 2:
#         sec_score = 7.5
#     elif bandit_issues <= 5:
#         sec_score = 5.0
#     else:
#         sec_score = 2.0
#     sec_weight = 0.20

#     # Tests: pass ratio
#     passed = tests["summary"]["passed"] if tests["summary"] else 0
#     failed = tests["summary"]["failed"] if tests["summary"] else 0
#     total = (passed or 0) + (failed or 0)
#     ratio = (passed / total) if total else 0.0
#     test_score = ratio * 10.0
#     test_weight = 0.20

#     weighted = (
#         style_score * style_weight
#         + cc_score * cc_weight
#         + mi_score * mi_weight
#         + sec_score * sec_weight
#         + test_score * test_weight
#     )
#     final = round(weighted, 2)

#     breakdown = {
#         "style_score": round(style_score, 2),
#         "complexity_score": round(cc_score, 2),
#         "maintainability_score": round(mi_score, 2),
#         "security_score": round(sec_score, 2),
#         "tests_score": round(test_score, 2),
#     }
#     return {"overall": final, "breakdown": breakdown}







from typing import Dict, Any

def score_report(analysis: Dict[str, Any], tests: Dict[str, Any], coverage: Dict[str, Any] = None,
                 dependencies: Dict[str, Any] = None, file_types: Dict[str, Any] = None) -> Dict[str, Any]:
    """
    Expanded professional scoring system with multiple parameters.
    Each parameter is scored 0-10 and given feedback.
    """

    parameters = {}

    # --- Readability (flake8 issues) ---
    flake_issues = analysis.get("flake8", {}).get("issue_count", 10)
    readability_score = max(0.0, 10.0 - min(flake_issues, 10))
    parameters["readability"] = {
        "score": round(readability_score, 2),
        "feedback": "Readable code with minor style issues." if readability_score > 7 else "Too many style issues, improve readability with consistent formatting."
    }

    # --- Maintainability (radon MI) ---
    avg_mi = analysis.get("radon_mi", {}).get("average_mi", 50)
    mi_score = max(0.0, min(10.0, avg_mi / 10.0))
    parameters["maintainability"] = {
        "score": round(mi_score, 2),
        "feedback": "Good maintainability." if mi_score > 7 else "Refactor complex functions and improve documentation."
    }

    # --- Performance (radon CC) ---
    avg_cc = analysis.get("radon_cc", {}).get("average_complexity", 10)
    if avg_cc <= 5:
        perf_score = 9
    elif avg_cc <= 10:
        perf_score = 7
    elif avg_cc <= 20:
        perf_score = 5
    else:
        perf_score = 3
    parameters["performance"] = {
        "score": perf_score,
        "feedback": "Efficient code." if perf_score > 7 else "Performance can be improved by reducing cyclomatic complexity."
    }

    # --- Modularity ---
    modularity_score = 8 if avg_cc < 10 else 6
    parameters["modularity"] = {
        "score": modularity_score,
        "feedback": "Code is modular." if modularity_score >= 8 else "Consider breaking down large functions into smaller reusable components."
    }

    # --- Correctness (tests pass ratio) ---
    if tests and isinstance(tests, dict):
        summary = tests.get("summary") or {}
        passed = summary.get("passed", 0)
        failed = summary.get("failed", 0)
    else:
        passed, failed = 0, 0

    total = passed + failed
    correctness_ratio = (passed / total) if total else 0.0
    correctness_score = round(correctness_ratio * 10, 2)
    parameters["correctness"] = {
        "score": correctness_score,
        "feedback": "Tests confirm correctness." if correctness_score > 7 else "Some test cases fail, review correctness of logic." if total > 0 else "No tests available."
    }

    # --- Build/CI readiness (heuristic) ---
    ci_score = 8 if "requirements.txt" in (dependencies or {}) or "package.json" in (dependencies or {}) else 5
    parameters["build_ci_readiness"] = {
        "score": ci_score,
        "feedback": "Dependencies are managed properly." if ci_score >= 8 else "Missing or incomplete dependency definitions."
    }

    # --- Error Handling ---
    err_score = 7 if "try" in str(analysis).lower() else 5
    parameters["error_handling"] = {
        "score": err_score,
        "feedback": "Good error handling present." if err_score >= 7 else "Add more robust exception handling."
    }

    # --- Logic & Algorithm soundness ---
    logic_score = 7 if correctness_score > 7 else 5
    parameters["logic_soundness"] = {
        "score": logic_score,
        "feedback": "Algorithms appear sound." if logic_score > 6 else "Check edge cases and algorithm correctness."
    }

    # --- Tests (coverage + quality) ---
    avg_cov = 0
    if coverage:
        covered = sum(len(v.get("covered", [])) for v in coverage.values())
        missing = sum(len(v.get("missing", [])) for v in coverage.values())
        total_cov = covered + missing
        avg_cov = (covered / total_cov) * 100 if total_cov else 0
    test_quality_score = round((avg_cov / 10), 2)
    parameters["tests"] = {
        "score": test_quality_score,
        "feedback": f"Test coverage is {avg_cov:.1f}%. Improve coverage." if test_quality_score < 7 else "Good test coverage."
    }

    # --- Dependency Management ---
    dep_score = 8 if dependencies else 5
    parameters["dependency_management"] = {
        "score": dep_score,
        "feedback": "Dependencies well-defined." if dep_score >= 8 else "Missing dependency definitions."
    }

    # --- Extensibility & Scalability ---
    scalability_score = 8 if modularity_score > 7 else 6
    parameters["scalability"] = {
        "score": scalability_score,
        "feedback": "Codebase is extensible." if scalability_score >= 8 else "Refactor to improve scalability."
    }

    # --- Frontend checks ---
    if file_types and "html" in file_types:
        parameters["html_css_semantics"] = {
            "score": 7,
            "feedback": "HTML/CSS structure looks semantic."  # Placeholder (could be expanded)
        }
    if file_types and "css" in file_types:
        parameters["responsiveness"] = {
            "score": 7,
            "feedback": "CSS has some responsive patterns (media queries, flex/grid)."  # Placeholder
        }

    # --- Final Overall Score (equal weights) ---
    overall = round(sum(v["score"] for v in parameters.values()) / len(parameters), 2)

    return {
        "overall": overall,
        "parameters": parameters
    }
