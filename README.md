# 💳 AI Expense Tracker & Spending Forecast

**🌐 Live Demo (No setup / No Docker required):** [Open Web App] (https://personal-finance-backend-zj9taem2ebxek9uxyjeygd.streamlit.app/)

AI-driven personal expense tracker that parses bank statements (CSV), automatically classifies transactions into categories, and forecasts spending for the next 30 days.

## 🚀 Features
- **Interactive Web Dashboard (Streamlit):** Upload any CSV bank statement or click one button to load `sample_statement.csv`.
- **Automatic Categorization:** Local merchant matching layer + FastAPI LLM categorization endpoint (OpenAI + Pydantic + Redis caching).
- **Spending Analytics & Forecast:** Category breakdown, daily spending trend, and 30-day forecast.
- **Sample Data Included:** Ready-to-use `sample_statement.csv` with 20 test transactions.

## 🛠️ How to Setup Project

1. Clone the repository:
   ```bash
   git clone (https://github.com/elena1311l/personal-finance-backend.git)
   cd personal-finance-backend
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # Linux/macOS:
   source .venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## ▶️ How to Run Standard Workflow

### Option A: Interactive Web UI (Recommended)
Run the visual dashboard directly in your browser:
```bash
streamlit run app.py
```
Then click **"Завантажити тестові дані (sample_statement.csv)"** or upload your own CSV file (`id,date,merchant,amount`).

### Option B: FastAPI Backend (Optional)
1. Start the API server:
   ```bash
   uvicorn main:app --reload
   ```
2. Verify health check:
   ```bash
   curl -X GET "(http://127.0.0.1:8000/health)"
   ```
3. Upload the included sample CSV file:
   ```bash
   curl -X POST "[(http://127.0.0.1:8000/api/v1/transactions/upload)" -F "file=@sample_statement.csv;type=text/csv"
   ```
4. Open interactive Swagger docs in your browser: `http://127.0.0.1:8000/docs`
