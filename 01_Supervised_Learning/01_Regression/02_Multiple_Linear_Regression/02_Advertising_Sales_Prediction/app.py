
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AdPredict | Sales Intelligence",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# 2. CUSTOM CSS
# ==========================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #f4f7fc;
}

.block-container {
    max-width: 1350px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

[data-testid="stSidebar"] {
    background: #101d35;
}

[data-testid="stSidebar"] * {
    color: #e2e8f0;
}

.brand {
    font-size: 25px;
    font-weight: 800;
    color: white;
    padding: 15px 0 5px 0;
}

.brand span {
    color: #60a5fa;
}

.sidebar-note {
    color: #94a3b8;
    font-size: 12px;
    line-height: 1.7;
}

.hero {
    background: linear-gradient(115deg, #142c50, #2563a6);
    padding: 35px 38px;
    border-radius: 20px;
    color: white;
    margin-bottom: 28px;
    box-shadow: 0 12px 30px rgba(37, 99, 166, 0.15);
}

.hero h1 {
    font-size: 35px;
    font-weight: 800;
    color: white;
    margin: 0;
}

.hero p {
    color: #dbeafe;
    font-size: 14px;
    margin-top: 10px;
}

.eyebrow {
    color: #93c5fd;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
    margin-bottom: 10px;
}

.section-title {
    font-size: 21px;
    font-weight: 750;
    color: #172554;
    margin: 20px 0 5px;
}

.section-subtitle {
    color: #64748b;
    font-size: 13px;
    margin-bottom: 18px;
}

.input-panel {
    background: white;
    padding: 20px;
    border-radius: 16px;
    border: 1px solid #e2e8f0;
    box-shadow: 0 4px 15px rgba(15, 23, 42, 0.035);
    min-height: 90px;
}

.input-title {
    font-size: 16px;
    font-weight: 750;
    color: #172554;
}

.input-desc {
    font-size: 12px;
    color: #64748b;
    margin-top: 5px;
}

div[data-testid="stSlider"] {
    padding: 8px 5px 0;
}

div[data-testid="stSlider"] label {
    font-weight: 600;
    color: #334155;
}

div.stButton > button,
div[data-testid="stFormSubmitButton"] > button {
    height: 52px;
    border-radius: 11px;
    background: #2563eb;
    color: white;
    border: none;
    font-weight: 700;
    font-size: 15px;
}

div.stButton > button:hover,
div[data-testid="stFormSubmitButton"] > button:hover {
    background: #1d4ed8;
    color: white;
    border: none;
}

.result-panel {
    background: linear-gradient(120deg, #102b50, #1e4d83);
    border-radius: 20px;
    padding: 30px;
    text-align: center;
    color: white;
    margin-top: 25px;
    box-shadow: 0 10px 28px rgba(30, 77, 131, 0.15);
}

.result-label {
    color: #bfdbfe;
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 1.5px;
}

.result-value {
    color: white;
    font-size: 52px;
    font-weight: 800;
    padding: 8px 0;
}

.result-description {
    color: #dbeafe;
    font-size: 13px;
}

.info-card {
    background: white;
    padding: 18px;
    border-radius: 14px;
    border: 1px solid #e2e8f0;
    margin-top: 12px;
}

.info-label {
    color: #64748b;
    font-size: 12px;
}

.info-value {
    color: #172554;
    font-size: 23px;
    font-weight: 750;
    margin-top: 5px;
}

.footer {
    text-align: center;
    color: #94a3b8;
    font-size: 12px;
    padding: 35px 0 10px;
}

hr {
    border-color: #e2e8f0;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. MODEL LOADING
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "model" / "model.pkl"
SCALER_PATH = BASE_DIR / "model" / "scaler.pkl"


@st.cache_resource
def load_artifacts():

    model = joblib.load(MODEL_PATH)
    scaler = joblib.load(SCALER_PATH)

    return model, scaler


try:

    model, scaler = load_artifacts()

except FileNotFoundError:

    st.error(
        "Model files not found. "
        "Check model/model.pkl and model/scaler.pkl."
    )

    st.stop()


# ==========================================
# 4. SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown(
        '<div class="brand">Ad<span>Predict.</span></div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sidebar-note">'
        'SALES INTELLIGENCE PLATFORM'
        '</div>',
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("### 📊 Dashboard")

    st.markdown(
        """
        <div class="sidebar-note">
        Predict product sales using advertising
        investment across multiple marketing channels.
        </div>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("### 🤖 Model Information")

    st.markdown(
        """
        <div class="sidebar-note">
        <b>Algorithm</b><br>
        Multiple Linear Regression<br><br>

        <b>Preprocessing</b><br>
        StandardScaler<br><br>

        <b>Input Features</b><br>
        TV, Radio, Newspaper<br><br>

        <b>Model R² Score</b><br>
        89.94%
        </div>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown(
        '<div class="sidebar-note">'
        'Built with Python and Streamlit.'
        '</div>',
        unsafe_allow_html=True
    )


# ==========================================
# 5. MAIN HEADER
# ==========================================

st.markdown("""
<div class="hero">
    <div class="eyebrow">MACHINE LEARNING · SALES ANALYTICS</div>
    <h1>Advertising Sales Predictor</h1>
    <p>
        Turn your advertising investments into data-driven
        sales predictions.
    </p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# 6. INPUT SECTION
# ==========================================

st.markdown(
    '<div class="section-title">Advertising Investment</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">'
    'Configure your marketing budget for each advertising channel.'
    '</div>',
    unsafe_allow_html=True
)


with st.form("prediction_form"):

    col1, col2, col3 = st.columns(3)

    with col1:

        st.markdown("""
        <div class="input-panel">
            <div class="input-title">📺 TV Advertising</div>
            <div class="input-desc">
                Television marketing budget
            </div>
        </div>
        """, unsafe_allow_html=True)

        tv = st.slider(
            "TV Budget",
            0.0, 300.0, 100.0, 1.0
        )

    with col2:

        st.markdown("""
        <div class="input-panel">
            <div class="input-title">📻 Radio Advertising</div>
            <div class="input-desc">
                Radio marketing budget
            </div>
        </div>
        """, unsafe_allow_html=True)

        radio = st.slider(
            "Radio Budget",
            0.0, 50.0, 25.0, 1.0
        )

    with col3:

        st.markdown("""
        <div class="input-panel">
            <div class="input-title">📰 Newspaper Advertising</div>
            <div class="input-desc">
                Newspaper marketing budget
            </div>
        </div>
        """, unsafe_allow_html=True)

        newspaper = st.slider(
            "Newspaper Budget",
            0.0, 120.0, 30.0, 1.0
        )

    st.write("")

    predict_button = st.form_submit_button(
        "🚀  Generate Sales Prediction",
        use_container_width=True
    )


# ==========================================
# 7. INVESTMENT SUMMARY
# ==========================================

st.markdown(
    '<div class="section-title">Investment Overview</div>',
    unsafe_allow_html=True
)

c1, c2, c3 = st.columns(3)

with c1:

    st.markdown(f"""
    <div class="info-card">
        <div class="info-label">TV Investment</div>
        <div class="info-value">{tv:.1f}</div>
    </div>
    """, unsafe_allow_html=True)

with c2:

    st.markdown(f"""
    <div class="info-card">
        <div class="info-label">Radio Investment</div>
        <div class="info-value">{radio:.1f}</div>
    </div>
    """, unsafe_allow_html=True)

with c3:

    st.markdown(f"""
    <div class="info-card">
        <div class="info-label">Newspaper Investment</div>
        <div class="info-value">{newspaper:.1f}</div>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# 8. PREDICTION
# ==========================================

if predict_button:

    try:

        feature_names = list(scaler.feature_names_in_)

        feature_values = {
            "TV": tv,
            "tv": tv,
            "Radio": radio,
            "radio": radio,
            "Newspaper": newspaper,
            "newspaper": newspaper
        }

        input_data = pd.DataFrame(
            [[feature_values[name] for name in feature_names]],
            columns=feature_names
        )

        scaled_data = scaler.transform(input_data)

        prediction = float(model.predict(scaled_data)[0])

        st.session_state["prediction"] = prediction

    except Exception as e:

        st.error(f"Prediction Error: {e}")


# ==========================================
# 9. RESULT DISPLAY
# ==========================================

if "prediction" in st.session_state:

    prediction = st.session_state["prediction"]

    st.markdown(f"""
    <div class="result-panel">
        <div class="result-label">
            ESTIMATED PRODUCT SALES
        </div>
        <div class="result-value">
            {prediction:.2f}
        </div>
        <div class="result-description">
            Prediction generated by Multiple Linear Regression
        </div>
    </div>
    """, unsafe_allow_html=True)

