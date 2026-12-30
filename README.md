# ArchPractice: LLD Practice Platform MVP

> A lightweight practice platform designed to help software engineering learners master Low-Level Design (LLD), submit domain models, and receive instant architectural feedback.

## Demo & Walkthrough
- **Loom Video:** [Watch the 60‑second walkthrough link here]

## Tech Stack
- **Backend:** FastAPI, Python, Pydantic
- **Evaluation:** Hybrid engine combining deterministic keyword/class checks with Gemini LLM architectural reasoning
- **Frontend:** Single‑page responsive interface styled with Tailwind CSS
- **Testing:** Pytest

## Prerequisites
- Python **3.10+**
- **pip** (comes with Python)
- (Optional) Gemini API key for AI‑enhanced feedback. Set it as `GEMINI_API_KEY` in your environment.

## Setup & Run Locally
1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/lld-practice-studio.git
   cd lld-practice-studio
   ```
2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```
3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
4. **Configure the Gemini API key** (if you want AI feedback)
   ```bash
   export GEMINI_API_KEY=your_api_key_here   # On Windows: set GEMINI_API_KEY=your_api_key_here
   ```
5. **Run the application**
   ```bash
   uvicorn main:app --reload
   ```
   The server will start at `http://127.0.0.1:8000`.

6. **Open the UI**
   Navigate to `http://127.0.0.1:8000` in your browser. The frontend is served directly by FastAPI.

## Running Tests
```bash
pytest -q
```
All tests should pass, confirming that the API endpoints behave as expected.

## Project Structure
- `main.py` – FastAPI application, endpoints, and hybrid evaluation logic.
- `test_app.py` – Basic integration tests using FastAPI's TestClient.
- `README.md` – This documentation.
- `AI_USAGE.md` – Notes on how AI was used during development.
- `RESEARCH.md` – Background research and product rationale.

## Contributing
Feel free to open issues or submit pull requests. Keep changes focused on bug fixes, readability, or small enhancements; avoid large redesigns.

---
*This project is for educational purposes and is not intended for production use.*