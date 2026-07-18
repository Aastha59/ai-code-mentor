# import zipfile, tempfile, os, shutil, json
# from .analyzers.static_analyzer import analyze_code_str
# from .analyzers.test_runner import create_and_run_tests
# from .analyzers.optimizer import auto_format, suggest_refactor
# from .analyzers.compatibility import check_compatibility
# from .analyzers.scorer import score_report
# from .llm import llm
# from coverage import Coverage

# async def automate_test_project(zip_file):
#     with tempfile.TemporaryDirectory() as tmpdir:
#         zippath = os.path.join(tmpdir, "project.zip")
#         with open(zippath, "wb") as f:
#             f.write(await zip_file.read())
#         with zipfile.ZipFile(zippath, "r") as zip_ref:
#             zip_ref.extractall(tmpdir)
#         py_files = [os.path.join(root, f)
#             for root, _, files in os.walk(tmpdir)
#             for f in files if f.endswith('.py')]
#         results = []
#         full_cov = Coverage(data_file=os.path.join(tmpdir, ".coverage"))
#         full_cov.start()
#         for path in py_files:
#             code = open(path, "r", encoding="utf-8").read()
#             analysis = analyze_code_str(code)
#             tests = create_and_run_tests(code)
#             compatibility = check_compatibility(code)
#             formatted = auto_format(code)
#             refactor = suggest_refactor(code)
#             score = score_report(analysis, tests)
#             results.append({
#                 "file": os.path.relpath(path, tmpdir),
#                 "analysis": analysis,
#                 "tests": tests,
#                 "compatibility": compatibility,
#                 "formatted_code": formatted["formatted_code"],
#                 "refactor_suggestion": refactor,
#                 "score": score,
#             })
#         full_cov.stop()
#         full_cov.save()
#         # Analyze coverage
#         coverage_report = {}
#         for file in py_files:
#             rel = os.path.relpath(file, tmpdir)
#             try:
#                 analysis = full_cov.analysis(file)
#                 coverage_report[rel] = {
#                     "covered": analysis[1],
#                     "missing": analysis[1]
#             }
#             except Exception:
#                 continue
#         # AI review (LLM synthesis)
#         review_prompt = (
#             f"You're an expert code reviewer. Given the following per-file test coverage, uncovered lines with code, static analysis and test results, "
#             f"write a holistic review with strengths, weaknesses, and next priorities:\n\n"
#             f"Coverage summary:\n{json.dumps(coverage_report)}\n\n"
#             f"Issues:\n{json.dumps(results)}\n"
#         )
#         review_text = llm.complete(
#             "You are a senior software engineer reviewing a python codebase",
#             review_prompt,
#             max_tokens=1800,
#         )
#         return {
#             "files": results,
#             "coverage": coverage_report,
#             "llm_review": review_text or "AI review unavailable."
#         }










# import zipfile, tempfile, os, shutil, json
# from .analyzers.static_analyzer import analyze_code_str
# from .analyzers.test_runner import create_and_run_tests
# from .analyzers.optimizer import auto_format, suggest_refactor
# from .analyzers.compatibility import check_compatibility
# from .analyzers.scorer import score_report
# from .llm import llm
# from coverage import Coverage


# async def automate_test_project(zip_file):
#     with tempfile.TemporaryDirectory() as tmpdir:
#         zippath = os.path.join(tmpdir, "project.zip")
#         with open(zippath, "wb") as f:
#             f.write(await zip_file.read())
#         with zipfile.ZipFile(zippath, "r") as zip_ref:
#             zip_ref.extractall(tmpdir)
#         py_files = [os.path.join(root, f)
#             for root, _, files in os.walk(tmpdir)
#             for f in files if f.endswith('.py')]
#         results = []
#         full_cov = Coverage(data_file=os.path.join(tmpdir, ".coverage"))
#         full_cov.start()
#         for path in py_files:
#             code = open(path, "r", encoding="utf-8").read()
#             analysis = analyze_code_str(code)
#             tests = create_and_run_tests(code)
#             compatibility = check_compatibility(code)
#             formatted = auto_format(code)
#             refactor = suggest_refactor(code)
#             score = score_report(analysis, tests)
#             results.append({
#                 "file": os.path.relpath(path, tmpdir),
#                 "analysis": analysis,
#                 "tests": tests,
#                 "compatibility": compatibility,
#                 "formatted_code": formatted["formatted_code"],
#                 "refactor_suggestion": refactor,
#                 "score": score,
#             })
#         full_cov.stop()
#         full_cov.save()
#         # Analyze coverage
#         coverage_report = {}
#         for file in py_files:
#             rel = os.path.relpath(file, tmpdir)
#             try:
#                 analysis = full_cov.analysis(file)
#                 coverage_report[rel] = {
#                     "covered": analysis[1],  # Covered lines
#                     "missing": analysis[1],  # Missing lines (was incorrectly coverage[2])
#                 }
#             except Exception:
#                 continue
#         # AI review (LLM synthesis)
#         review_prompt = (
#             f"You're an expert code reviewer. Given the following per-file test coverage, uncovered lines with code, static analysis and test results, "
#             f"write a holistic review with strengths, weaknesses, and next priorities:\n\n"
#             f"Coverage summary:\n{json.dumps(coverage_report)}\n\n"
#             f"Issues:\n{json.dumps(results)}\n"
#         )
#         review_text = llm.complete(
#             "You are a senior software engineer reviewing a python codebase",
#             review_prompt,
#             max_tokens=1800,
#         )
#         return {
#             "files": results,
#             "coverage": coverage_report,
#             "llm_review": review_text or "AI review unavailable."
#         }








# import zipfile, tempfile, os, shutil, json
# from .analyzers.static_analyzer import analyze_code_str
# from .analyzers.test_runner import create_and_run_tests
# from .analyzers.optimizer import auto_format, suggest_refactor
# from .analyzers.compatibility import check_compatibility
# from .analyzers.scorer import score_report
# from .llm import llm
# from coverage import Coverage


# async def automate_test_project(zip_file):
#     import concurrent.futures
#     with tempfile.TemporaryDirectory() as tmpdir:
#         zippath = os.path.join(tmpdir, "project.zip")
#         with open(zippath, "wb") as f:
#             f.write(await zip_file.read())
#         with zipfile.ZipFile(zippath, "r") as zip_ref:
#             # Extract all except node_modules to avoid Windows path length issues
#             for member in zip_ref.infolist():
#                 if 'node_modules' in member.filename.split(os.sep):
#                     continue
#                 try:
#                     zip_ref.extract(member, tmpdir)
#                 except Exception as e:
#                     print(f"Skipping {member.filename} due to error: {e}")
#         py_files = [os.path.join(root, f)
#             for root, _, files in os.walk(tmpdir)
#             for f in files if f.endswith('.py')]

#         # --- Batch static analysis ---
#         # Run flake8, radon, bandit on the whole extracted dir
#         batch_analysis = analyze_code_str("\n".join([open(f, encoding="utf-8").read() for f in py_files]))

#         # --- Parallel per-file analysis (except LLM) ---
#         def analyze_file(path):
#             code = open(path, "r", encoding="utf-8").read()
#             compatibility = check_compatibility(code)
#             formatted = auto_format(code)
#             # Only call LLM for main files (e.g., __main__.py, app.py, main.py, or first file)
#             basename = os.path.basename(path)
#             call_llm = basename in {"app.py", "main.py", "__main__.py"} or path == py_files[0]
#             refactor = suggest_refactor(code) if call_llm else None
#             # Only generate tests for main files
#             tests = create_and_run_tests(code) if call_llm else {"generated_test": None, "summary": None}
#             score = score_report(batch_analysis, tests)
#             return {
#                 "file": os.path.relpath(path, tmpdir),
#                 "compatibility": compatibility,
#                 "formatted_code": formatted["formatted_code"],
#                 "refactor_suggestion": refactor,
#                 "tests": tests,
#                 "score": score,
#             }

#         results = []
#         progress = {"total": len(py_files), "done": 0}
#         with concurrent.futures.ThreadPoolExecutor() as executor:
#             future_to_path = {executor.submit(analyze_file, path): path for path in py_files}
#             for future in concurrent.futures.as_completed(future_to_path):
#                 res = future.result()
#                 results.append(res)
#                 progress["done"] += 1

#         # --- Run coverage for the whole project ---
#         full_cov = Coverage(data_file=os.path.join(tmpdir, ".coverage"))
#         full_cov.start()
#         # Run all files in one go (simulate import)
#         for path in py_files:
#             try:
#                 exec(open(path, encoding="utf-8").read(), {})
#             except Exception:
#                 pass
#         full_cov.stop()
#         full_cov.save()
#         coverage_report = {}
#         for file in py_files:
#             rel = os.path.relpath(file, tmpdir)
#             try:
#                 analysis = full_cov.analysis(file)
#                 coverage_report[rel] = {
#                     "covered": analysis[1],
#                     "missing": analysis[2],
#                 }
#             except Exception:
#                 continue

#         # --- AI review (LLM synthesis) ---
#         review_prompt = (
#             f"You're an expert code reviewer. Given the following per-file test coverage, uncovered lines with code, static analysis and test results, "
#             f"write a holistic review with strengths, weaknesses, and next priorities:\n\n"
#             f"Coverage summary:\n{json.dumps(coverage_report)}\n\n"
#             f"Issues:\n{json.dumps(results)}\n"
#         )
#         review_text = llm.complete(
#             "You are a senior software engineer reviewing a python codebase",
#             review_prompt,
#             max_tokens=1800,
#         )
#         return {
#             "files": results,
#             "coverage": coverage_report,
#             "llm_review": review_text or "AI review unavailable.",
#             "progress": progress
#         }



# # readability, maintainability, performance, modularity, correctness, build, error handling, logic, tests, dependency management, extensibility, html/css semantics, responsiveness











import zipfile, tempfile, os, json
from .analyzers.static_analyzer import analyze_code_str
from .analyzers.test_runner import create_and_run_tests
from .analyzers.optimizer import auto_format, suggest_refactor
from .analyzers.compatibility import check_compatibility
from .analyzers.scorer import score_report
from .llm import llm
from coverage import Coverage
import concurrent.futures


async def automate_test_project(zip_file):
    with tempfile.TemporaryDirectory() as tmpdir:
        zippath = os.path.join(tmpdir, "project.zip")
        with open(zippath, "wb") as f:
            f.write(await zip_file.read())

        # --- Extract zip (skip node_modules for speed) ---
        with zipfile.ZipFile(zippath, "r") as zip_ref:
            for member in zip_ref.infolist():
                if 'node_modules' in member.filename.split(os.sep):
                    continue
                try:
                    zip_ref.extract(member, tmpdir)
                except Exception as e:
                    print(f"Skipping {member.filename} due to error: {e}")

        py_files = [os.path.join(root, f)
            for root, _, files in os.walk(tmpdir)
            for f in files if f.endswith('.py')]

        # --- Collect dependency metadata ---
        dependencies = {}
        if os.path.exists(os.path.join(tmpdir, "requirements.txt")):
            dependencies["requirements.txt"] = open(os.path.join(tmpdir, "requirements.txt")).read()
        if os.path.exists(os.path.join(tmpdir, "package.json")):
            dependencies["package.json"] = open(os.path.join(tmpdir, "package.json")).read()

        # --- Detect file types ---
        file_types = set()
        for root, _, files in os.walk(tmpdir):
            for f in files:
                if f.endswith(".html"):
                    file_types.add("html")
                if f.endswith(".css"):
                    file_types.add("css")

        # --- Batch static analysis ---
        batch_analysis = analyze_code_str("\n".join([open(f, encoding="utf-8").read() for f in py_files]))

        # --- File analysis ---
        def analyze_file(path):
            code = open(path, "r", encoding="utf-8").read()
            compatibility = check_compatibility(code)
            formatted = auto_format(code)
            basename = os.path.basename(path)
            call_llm = basename in {"app.py", "main.py", "__main__.py"} or path == py_files[0]
            refactor = suggest_refactor(code) if call_llm else None
            tests = create_and_run_tests(code) if call_llm else {"generated_test": None, "summary": None}
            score = score_report(batch_analysis, tests, file_types=file_types, dependencies=dependencies)
            return {
                "file": os.path.relpath(path, tmpdir),
                "compatibility": compatibility,
                "formatted_code": formatted["formatted_code"],
                "refactor_suggestion": refactor,
                "tests": tests,
                "score": score,
            }

        results = []
        progress = {"total": len(py_files), "done": 0}
        with concurrent.futures.ThreadPoolExecutor() as executor:
            future_to_path = {executor.submit(analyze_file, path): path for path in py_files}
            for future in concurrent.futures.as_completed(future_to_path):
                res = future.result()
                results.append(res)
                progress["done"] += 1

        # --- Coverage analysis ---
        full_cov = Coverage(data_file=os.path.join(tmpdir, ".coverage"))
        full_cov.start()
        for path in py_files:
            try:
                exec(open(path, encoding="utf-8").read(), {})
            except Exception:
                pass
        full_cov.stop()
        full_cov.save()
        coverage_report = {}
        for file in py_files:
            rel = os.path.relpath(file, tmpdir)
            try:
                analysis = full_cov.analysis(file)
                coverage_report[rel] = {
                    "covered": analysis[1],
                    "missing": analysis[2],
                }
            except Exception:
                continue

        # --- AI holistic review ---
        review_prompt = (
            f"You're an expert code reviewer. Given the following per-file test coverage, uncovered lines, static analysis and test results, "
            f"write a holistic review with strengths, weaknesses, and next priorities:\n\n"
            f"Coverage summary:\n{json.dumps(coverage_report)}\n\n"
            f"Issues:\n{json.dumps(results)}\n"
        )
        review_text = llm.complete(
            "You are a senior software engineer reviewing a python codebase",
            review_prompt,
            max_tokens=1800,
        )

        # --- Final Project Score ---
        project_score = score_report(batch_analysis, {"summary": {}}, coverage=coverage_report,
                                     dependencies=dependencies, file_types=file_types)

        return {
            "files": results,
            "coverage": coverage_report,
            "project_score": project_score,
            "llm_review": review_text or "AI review unavailable.",
            "progress": progress
        }
