# AI Code Mentor

An AI-powered code reviewer, test generator, optimizer, and scoring engine (out of 10), exposed via a REST API and CLI.

## Features
- Static analysis: Flake8, Radon (complexity), Bandit (security)
- Test generation: LLM-assisted + deterministic fallback
- Test execution: Pytest
- Optimization: Auto-format (Black/Isort) + AI refactor suggestions
- Compatibility checks
- Scoring with weights and breakdown
- REST API (FastAPI) + CLI

## Quickstart

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
