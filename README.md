# ArchPractice: LLD Practice Platform MVP

> A lightweight practice platform designed to help software engineering learners master Low-Level Design (LLD), submit domain models, and receive instant architectural feedback.

## Demo & Walkthrough
- **Loom Video:** [Watch the 60‑second walkthrough link here]

## Tech Stack
- **Backend:** FastAPI, Python, Pydantic
- **Evaluation:** Hybrid engine combining deterministic keyword/class checks with Gemini LLM architectural reasoning
- **Frontend:** Single‑page responsive interface styled with Tailwind CSS
- **Testing:** Pytest

## Setup & Run Locally
1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/lld-practice-studio.git
   cd lld-practice-studio
   ```
2. **Create a virtual environment** (optional but recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows use `venv\Scripts\activate`
   ```
3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
   *If a `requirements.txt` file is not present, install the core packages manually:*
   ```bash
   pip install fastapi uvicorn pydantic google-generativeai
   ```
4. **Configure the Gemini API key** (optional – the app works in fallback mode without it)
   ```bash
   export GEMINI_API_KEY=your_gemini_api_key   # Linux/macOS
   set GEMINI_API_KEY=your_gemini_api_key      # Windows CMD
   ```
5. **Run the application**
   ```bash
   uvicorn main:app --reload
   ```
   The server will start at `http://127.0.0.1:8000`. Open this URL in a browser to use the UI.

## Running Tests
```bash
pytest -q
```
The test suite validates the problem list endpoint and the submission workflow.

## Project Structure
- `main.py` – FastAPI application, problem database, evaluation logic, and UI HTML.
- `test_app.py` – Basic integration tests using FastAPI's TestClient.
- `README.md` – This documentation.
- `AI_USAGE.md` & `RESEARCH.md` – Design rationale and research notes.

Feel free to explore, extend the problem set, or improve the evaluation heuristics!
