# Copilot agent instructions for "LangChain Models"

Summary
- This repo contains small LangChain experiments and wrappers for LLM backends. Primary artifacts:
  - `chatmodels/groq_model.py` — a thin adapter for a Groq chat model (uses `langchain_groq` in examples).
  - `test.py` — quick smoke script that prints the installed LangChain version.
  - `requirements.txt` — lists runtime dependencies (LangChain, OpenAI, Anthropic, Hugging Face, etc.).

What you should know (quick)
- Project intent: lightweight examples and model adapters for LangChain integrations. Expect small helper modules under `chatmodels/`.
- Testing: the repo contains a minimal `test.py` smoke script; there are no pytest suites by default but `chatmodels/groq_model.py` contains a stubbed test function `test_groq_model_version()` to guide unit tests.
- Environment: Python; dependencies are managed via `requirements.txt`. Use a virtual environment on Windows cmd.exe before installing.

How to run locally (Windows cmd.exe)
- Create and activate a venv, install deps, run smoke test:

  python -m venv .venv
  .venv\Scripts\activate
  python -m pip install -r requirements.txt
  python test.py

Patterns and conventions (do not invent)
- Adapter pattern: `chatmodels/groq_model.py` demonstrates a thin adapter wrapping a LangChain provider (see use of `langchain_groq.ChatGroq`). Keep adapters small and focused on translating config/inputs to LangChain client calls.
- Tests: prefer small, focused tests that exercise only the adapter surface (constructor/config parsing and a version/smoke call). The repo currently uses simple function-based tests rather than a test framework; if adding pytest, mirror the shape of `test_groq_model_version()`.
- Secrets/config: `requirements.txt` includes `python-dotenv`. Expect environment variables for API keys (OpenAI, Anthropic, etc.) in a `.env` file if needed.

Integration points
- LangChain and provider packages: `langchain`, `langchain-openai`, `langchain-anthropic`, `langchain-huggingface`, `langchain-google-genai`. Code will import provider-specific wrappers (e.g., `langchain_groq`) in `chatmodels/`.
- Hugging Face / Transformers: `requirements.txt` includes `transformers` and `huggingface-hub`. Loading local HF models should follow standard HF patterns; keep tokenizer/model loading outside request-hot paths.

Developer workflows & debugging
- Repro environment: replicate the exact Python deps with `pip install -r requirements.txt` inside a venv. There is no lockfile — pin versions if reproducible installs are required.
- Quick debug: run `python -i chatmodels/groq_model.py` to drop into interactive mode after module import (if module guarded by `if __name__ == '__main__'`). Use `print()`-based smoke checks like `test.py` currently does.

Examples to reference
- `test.py` — shows how the project checks runtime LangChain version.
- `chatmodels/groq_model.py` — shows adapter pattern and a placeholder test function.

When to ask for help
- If you encounter missing provider imports (e.g., `langchain_groq`), confirm whether the package is installed or if the adapter is a local/third-party utility.
- If you need to add CI or test runners, ask for guidance on preferred test frameworks and Python version pins.

Notes / Next steps
- Consider adding a `README.md` with run instructions and pinning versions in `requirements.txt` for reproducibility.
- If you want, I can: add a basic pytest-based test harness, pin dependencies, or create a simple CI workflow that runs the smoke test.

Please review these instructions and tell me any unclear or missing parts to iterate further.