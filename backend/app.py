from fastapi import FastAPI, File, UploadFile
from pydantic import BaseModel, Field
from .analyzers.static_analyzer import analyze_code_str
from .analyzers.test_runner import create_and_run_tests
from .analyzers.optimizer import auto_format, suggest_refactor
from .analyzers.compatibility import check_compatibility
from .analyzers.scorer import score_report
from .automate_project import automate_test_project

app = FastAPI(title="AI Code Mentor", version="2.0.0")

class AnalyzeRequest(BaseModel):
    language: str = Field(default="python")
    code: str

class OptimizeRequest(BaseModel):
    code: str


# 👇 Add this to avoid 404 on root
@app.get("/")
def root():
    return {"message": "Welcome to AI Code Mentor API", "version": "2.0.0"}


@app.post("/analyze")
def analyze(req: AnalyzeRequest):
    if req.language != "python":
        return {"error": "Only Python supported."}
    analysis = analyze_code_str(req.code)
    tests = create_and_run_tests(req.code)
    compatibility = check_compatibility(req.code)
    formatted = auto_format(req.code)
    refactor = suggest_refactor(req.code)
    score = score_report(analysis, tests)
    return {
        "analysis": analysis,
        "tests": tests,
        "compatibility": compatibility,
        "formatted_code": formatted["formatted_code"],
        "refactor_suggestion": refactor,
        "score": score
    }


@app.post("/optimize")
def optimize(req: OptimizeRequest):
    formatted = auto_format(req.code)
    refactor = suggest_refactor(req.code)
    return {
        "formatted_code": formatted["formatted_code"],
        "refactor_suggestion": refactor
    }


# File upload for automation (for professional use)
@app.post("/api/automate-test")
async def automate_test(zip_file: UploadFile = File(...)):
    return await automate_test_project(zip_file)
