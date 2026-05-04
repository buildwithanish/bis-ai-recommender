from __future__ import annotations

import os

import requests
import streamlit as st


BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")


st.set_page_config(
    page_title="BIS Standard Recommendation System",
    page_icon="🏗️",
    layout="wide",
)


CUSTOM_CSS = """
<style>
    .stApp {
        background:
            radial-gradient(circle at top left, rgba(26, 43, 74, 0.85), transparent 34%),
            radial-gradient(circle at top right, rgba(18, 70, 62, 0.45), transparent 28%),
            linear-gradient(135deg, #070b14 0%, #101826 48%, #0e1522 100%);
        color: #e7eefc;
    }
    .block-container {
        padding-top: 2.2rem;
        padding-bottom: 2.5rem;
        max-width: 1180px;
    }
    .hero-card {
        padding: 2rem;
        border-radius: 24px;
        border: 1px solid rgba(143, 174, 255, 0.18);
        background: linear-gradient(160deg, rgba(17, 24, 39, 0.92), rgba(11, 18, 32, 0.88));
        box-shadow: 0 24px 60px rgba(0, 0, 0, 0.28);
        margin-bottom: 1.5rem;
    }
    .hero-title {
        font-size: 2.2rem;
        font-weight: 700;
        margin-bottom: 0.4rem;
        color: #f8fbff;
    }
    .hero-subtitle {
        font-size: 1rem;
        color: #aab8d6;
        line-height: 1.6;
        max-width: 760px;
    }
    .metric-chip {
        display: inline-block;
        padding: 0.45rem 0.8rem;
        border-radius: 999px;
        margin-right: 0.55rem;
        margin-top: 0.8rem;
        font-size: 0.86rem;
        color: #dce9ff;
        background: rgba(77, 125, 255, 0.16);
        border: 1px solid rgba(115, 154, 255, 0.18);
    }
    .result-card {
        background: linear-gradient(180deg, rgba(16, 22, 36, 0.96), rgba(10, 15, 26, 0.94));
        border: 1px solid rgba(128, 151, 190, 0.18);
        border-radius: 20px;
        padding: 1.2rem 1.2rem 1rem 1.2rem;
        margin-bottom: 1rem;
        box-shadow: 0 16px 36px rgba(0, 0, 0, 0.22);
    }
    .result-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 1rem;
        margin-bottom: 0.6rem;
    }
    .standard-code {
        display: inline-block;
        font-size: 0.8rem;
        font-weight: 700;
        letter-spacing: 0.04em;
        padding: 0.3rem 0.6rem;
        color: #9ed3ff;
        background: rgba(46, 108, 255, 0.18);
        border-radius: 999px;
        border: 1px solid rgba(110, 160, 255, 0.18);
    }
    .confidence-badge {
        font-size: 0.83rem;
        color: #d9ffe6;
        background: rgba(22, 163, 74, 0.18);
        border: 1px solid rgba(66, 194, 117, 0.18);
        border-radius: 999px;
        padding: 0.3rem 0.65rem;
        white-space: nowrap;
    }
    .result-title {
        font-size: 1.15rem;
        font-weight: 650;
        color: #f5f8ff;
        margin-bottom: 0.35rem;
    }
    .result-meta {
        font-size: 0.88rem;
        color: #90a3c4;
        margin-bottom: 0.8rem;
    }
    .result-body {
        color: #d4def2;
        line-height: 1.7;
        font-size: 0.95rem;
        margin-bottom: 0.8rem;
    }
    .explain-box {
        background: rgba(77, 125, 255, 0.08);
        border: 1px solid rgba(104, 147, 255, 0.16);
        border-radius: 14px;
        padding: 0.85rem 0.95rem;
        color: #d9e6ff;
        font-size: 0.92rem;
    }
    .section-label {
        color: #9cb0d0;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        font-size: 0.74rem;
        margin-bottom: 0.45rem;
        font-weight: 700;
    }
    .example-box {
        background: rgba(14, 20, 34, 0.88);
        border-radius: 16px;
        padding: 1rem;
        border: 1px solid rgba(120, 148, 196, 0.16);
    }
    div[data-testid="stSidebar"] {
        background: linear-gradient(180deg, rgba(11, 17, 27, 0.96), rgba(7, 10, 18, 0.98));
        border-left: 1px solid rgba(124, 144, 182, 0.12);
    }
    textarea, input {
        color: #f5f8ff !important;
    }
</style>
"""


def render_hero() -> None:
    st.markdown(
        """
        <div class="hero-card">
            <div class="hero-title">BIS Standard Recommendation System</div>
            <div class="hero-subtitle">
                Accelerating MSE compliance using an AI-style retrieval workflow. This prototype maps a
                product description to the most relevant BIS standards and explains why each recommendation matters.
            </div>
            <span class="metric-chip">RAG-style retrieval</span>
            <span class="metric-chip">FastAPI backend</span>
            <span class="metric-chip">FAISS-compatible search</span>
            <span class="metric-chip">Hackathon-ready UI</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


def fetch_recommendations(product_description: str) -> dict:
    response = requests.post(
        f"{BACKEND_URL}/recommend",
        json={"product_description": product_description},
        timeout=20,
    )
    response.raise_for_status()
    return response.json()


def render_result_card(item: dict, rank: int) -> None:
    matched_keywords = ", ".join(item.get("matched_keywords", [])) or "category-level match"
    st.markdown(
        f"""
        <div class="result-card">
            <div class="result-header">
                <span class="standard-code">#{rank} | {item["standard_id"]}</span>
                <span class="confidence-badge">Confidence {int(item["confidence_score"] * 100)}%</span>
            </div>
            <div class="result-title">{item["title"]}</div>
            <div class="result-meta">{item["category"]} | Matched terms: {matched_keywords}</div>
            <div class="section-label">Short Explanation</div>
            <div class="result-body">{item["explanation"]}</div>
            <div class="section-label">Explainability</div>
            <div class="explain-box">{item["explainability"]}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
render_hero()

with st.sidebar:
    st.markdown("### System Snapshot")
    st.write("Prototype scope: BIS standard discovery for construction materials.")
    st.write(f"Backend API: `{BACKEND_URL}`")
    st.markdown("### Covered Domains")
    st.write("- Cement")
    st.write("- Steel")
    st.write("- Concrete & Aggregates")
    st.markdown("### Sample Prompts")
    st.markdown(
        """
        <div class="example-box">
            High-strength cement for structural columns<br><br>
            TMT steel bars for reinforced concrete buildings<br><br>
            Crushed stone aggregates for ready-mix concrete
        </div>
        """,
        unsafe_allow_html=True,
    )


col_left, col_right = st.columns([1.8, 1.0], gap="large")

with col_left:
    st.markdown("### Enter Product Description")
    product_description = st.text_area(
        "Describe the material or product",
        placeholder="Example: We manufacture TMT steel bars for reinforced concrete structures.",
        height=180,
        label_visibility="collapsed",
    )
    submit = st.button("Get Recommendations", type="primary", use_container_width=True)

with col_right:
    st.markdown("### How It Works")
    st.info(
        "The backend routes the description to a material category, builds a simple keyword vector, "
        "retrieves the closest BIS entries, and returns a ranked list with concise explanations."
    )
    st.markdown("### Demo Flow")
    st.write("1. Enter a product description.")
    st.write("2. The app simulates AI retrieval.")
    st.write("3. Review ranked BIS standards with confidence and explainability.")


if submit:
    if not product_description.strip():
        st.warning("Please enter a product description before requesting recommendations.")
    else:
        try:
            with st.spinner("Analyzing product and retrieving BIS standards..."):
                payload = fetch_recommendations(product_description.strip())

            st.success(
                f"Detected category: {payload['detected_category']} | "
                f"Mode: {payload['retrieval_mode']} | "
                f"Processing time: {payload['processing_time_ms']} ms"
            )
            st.markdown("### Recommended BIS Standards")
            for rank, item in enumerate(payload["standards"], start=1):
                render_result_card(item, rank)
        except requests.exceptions.RequestException:
            st.error(
                "Unable to reach the backend API. Start the FastAPI server from the project root using "
                "`uvicorn backend.main:app --reload`, then try again."
            )
