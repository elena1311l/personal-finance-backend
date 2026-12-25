import streamlit as st
import pandas as pd
import numpy as np
from pathlib import Path

st.set_page_config(page_title="AI Expense Tracker & Forecast", page_icon="💳", layout="wide")

st.title("💳 AI Expense Tracker & Spending Forecast")
st.markdown(
    "Завантажте банківську виписку у форматі **CSV** (колонки: `date`, `merchant`, `amount`) "
    "або натисніть кнопку нижче, щоб протестувати додаток на готовому прикладі."
)

# --- Локальний шар категоризації (regex / словник) ---
CATEGORY_RULES = {
    "Groceries": ["silpo", "atb", "novus", "fora", "auchan", "megamarket"],
    "Transport": ["uber", "bolt", "uklon", "wog", "okko", "socar", "azk", "metro"],
    "Utilities": ["comunalni", "oblenergo", "vodokanal", "internet", "kyivstar", "lifecell", "gas"],
    "Health & Beauty": ["apteka", "eva", "prostor", "clinic"],
    "Shopping & Tech": ["rozetka", "comfy", "allo", "foxtrot"],
    "Entertainment & Subs": ["netflix", "spotify", "youtube", "cinema"],
    "Food & Coffee": ["coffee", "cafe", "restaurant", "mac", "kfc", "glovo"],
}

def categorize_merchant(merchant: str) -> tuple[str, float]:
    name = str(merchant).lower()
    for category, keywords in CATEGORY_RULES.items():
        if any(kw in name for kw in keywords):
            return category, 0.96
    return "Other", 0.60

def load_sample_data() -> pd.DataFrame:
    sample_path = Path("data/sample_statement.csv")
    if sample_path.exists():
        return pd.read_csv(sample_path)
    return pd.DataFrame([
        {"id": 101, "date": "2026-11-01", "merchant": "SILPO KYIV UA", "amount": -450.50},
        {"id": 102, "date": "2026-11-02", "merchant": "UBER TRIP", "amount": -185.00},
        {"id": 103, "date": "2026-11-04", "merchant": "COMUNALNI OBLENERGO", "amount": -1450.00},
        {"id": 104, "date": "2026-11-07", "merchant": "ATB MARKET", "amount": -312.40},
        {"id": 105, "date": "2026-11-10", "merchant": "ROZETKA.COM.UA", "amount": -1899.00},
    ])

# --- Завантаження даних ---
col_upload, col_demo = st.columns([2, 1])
with col_upload:
    uploaded_file = st.file_uploader("Завантажити CSV-виписку", type=["csv"])
with col_demo:
    st.write("")
    st.write("")
    use_sample = st.button("🚀 Завантажити тестові дані (sample_statement.csv)", use_container_width=True)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
elif use_sample or "demo_df" not in st.session_state:
    df = load_sample_data()
    st.session_state["demo_df"] = df
else:
    df = st.session_state["demo_df"]

if df is not None and not df.empty:
    df["date"] = pd.to_datetime(df["date"])
    df["spend"] = df["amount"].abs()

    categories_and_conf = df["merchant"].apply(categorize_merchant)
    df["category"] = [c[0] for c in categories_and_conf]
    df["confidence"] = [c[1] for c in categories_and_conf]

    # --- Ключові метрики ---
    total_spend = df["spend"].sum()
    days_span = max((df["date"].max() - df["date"].min()).days, 1)
    daily_avg = total_spend / days_span
    forecast_30d = daily_avg * 30

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Усього транзакцій", len(df))
    m2.metric("Загальні витрати", f"{total_spend:,.2f} ₴")
    m3.metric("Середньоденні витрати", f"{daily_avg:,.2f} ₴")
    m4.metric("Прогноз на 30 днів", f"{forecast_30d:,.2f} ₴")

    st.divider()

    # --- Графіки ---
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("📊 Витрати за категоріями")
        cat_summary = df.groupby("category")["spend"].sum().sort_values(ascending=False)
        st.bar_chart(cat_summary)

    with c2:
        st.subheader("📈 Динаміка витрат по днях")
        daily_spend = df.groupby("date")["spend"].sum().sort_index()
        st.line_chart(daily_spend)

    # --- Таблиця з категоризацією ---
    st.subheader("🧾 Розпізнані транзакції")
    st.dataframe(
        df[["date", "merchant", "amount", "category", "confidence"]].sort_values("date", ascending=False),
        use_container_width=True,
        hide_index=True,
    )

    # --- Простий прогноз по категоріях ---
    st.subheader("🔮 Прогноз витрат на наступні 30 днів за категоріями")
    factor = 30.0 / days_span
    forecast_df = (cat_summary * factor).round(2).reset_index()
    forecast_df.columns = ["Категорія", "Очікувані витрати (30 днів), ₴"]
    st.dataframe(forecast_df, use_container_width=True, hide_index=True)
