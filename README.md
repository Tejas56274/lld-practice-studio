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
   *If a `requirements.txt` file is not present, install the core packages directly:*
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
   The server will start at `http://127.0.0.1:8000`.

6. **Open the UI**
   Navigate to `http://127.0.0.1:8000` in your browser. You can select a problem, write your class design, and submit it to receive instant feedback.

## API Endpoints
- `GET /api/problems` – Retrieve the list of available design problems.
- `POST /api/submit` – Submit a solution for evaluation. Body must match `SubmissionRequest` schema.
- `GET /api/attempts` – List all submitted attempts with scores and feedback.

## Running Tests
```bash
pytest test_app.py
```

## Contributing
Feel free to open issues or submit pull requests. Please keep changes focused on bug fixes, readability, or small enhancements – avoid large architectural changes.
