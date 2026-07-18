import argparse
from backend.analyzers.static_analyzer import analyze_code_str
from backend.analyzers.test_runner import create_and_run_tests
from backend.analyzers.optimizer import auto_format, suggest_refactor
from backend.analyzers.compatibility import check_compatibility
from backend.analyzers.scorer import score_report
from backend.utils.files import read_file, is_python_file

def main():
    parser = argparse.ArgumentParser(description="AI Code Mentor CLI")
    sub = parser.add_subparsers(dest="cmd", required=True)

    a = sub.add_parser("analyze", help="Analyze a Python file")
    a.add_argument("path", help="Path to a .py file")

    o = sub.add_parser("optimize", help="Optimize a Python file")
    o.add_argument("path", help="Path to a .py file")

    args = parser.parse_args()

    if args.cmd == "analyze":
        if not is_python_file(args.path):
            print("Provide a valid .py file")
            return
        code = read_file(args.path)
        analysis = analyze_code_str(code)
        tests = create_and_run_tests(code)
        compatibility = check_compatibility(code)
        formatted = auto_format(code)
        refactor = suggest_refactor(code) or ""
        score = score_report(analysis, tests)

        print("\n=== SCORE ===")
        print(score)
        print("\n=== ANALYSIS ===")
        print(analysis)
        print("\n=== TESTS ===")
        print(tests["summary"])
        print("\nGenerated test file:\n")
        print(tests["generated_test"])
        print("\n=== COMPATIBILITY ===")
        print(compatibility)
        print("\n=== FORMATTED CODE ===\n")
        print(formatted["formatted_code"])
        print("\n=== REFACTOR SUGGESTION ===\n")
        print(refactor)

    elif args.cmd == "optimize":
        if not is_python_file(args.path):
            print("Provide a valid .py file")
            return
        code = read_file(args.path)
        formatted = auto_format(code)
        refactor = suggest_refactor(code) or ""
        print("\n=== FORMATTED CODE ===\n")
        print(formatted["formatted_code"])
        print("\n=== REFACTOR SUGGESTION ===\n")
        print(refactor)


if __name__ == "__main__":
    main()
