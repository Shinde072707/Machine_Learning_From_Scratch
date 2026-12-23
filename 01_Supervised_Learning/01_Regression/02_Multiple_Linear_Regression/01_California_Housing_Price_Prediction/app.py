
import streamlit as st
import pandas as pd
import joblib

from pathlib import Path


# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="California House Price Prediction",
    page_icon="🏡",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# 2. PROJECT PATHS
# =====================================================

BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "model" / "model.pkl"
SCALER_PATH = BASE_DIR / "model" / "scaler.pkl"
LOGO_PATH = BASE_DIR / "image" / "house_logo.png"


# =====================================================
# 3. FEATURE NAMES
# =====================================================

FEATURES = [
    "Median_Income",
    "Median_House_Age",
    "Average_Rooms",
    "Average_Bedrooms",
    "Population",
    "Average_Occupants",
    "Latitude",
    "Longitude"
]


# =====================================================
# 4. LOAD MODEL AND SCALER
# =====================================================

@st.cache_resource
def load_model():

    model = joblib.load(MODEL_PATH)
    scaler = joblib.load(SCALER_PATH)

    return model, scaler


try:

    model, scaler = load_model()

except Exception as e:

    st.error(f"Error loading model or scaler: {e}")
    st.stop()


# =====================================================
# 5. CUSTOM CSS
# =====================================================

st.markdown("""
<style>

/* Main Background */

.stApp {
    background-color: #F8FAFC;
    color: #14213D;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}


/* Sidebar */

[data-testid="stSidebar"] {
    background-color: #262630;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] p {
    color: white !important;
}

[data-testid="stSidebar"] hr {
    border-color: #555560;
}


/* Headings */

h1, h2, h3 {
    color: #14213D !important;
    font-weight: 750 !important;
}


/* Input Labels */

div[data-testid="stNumberInput"] label {
    color: #14213D !important;
    font-weight: 600 !important;
}


/* Input Fields */

div[data-testid="stNumberInput"] input {
    background-color: white !important;
    color: #14213D !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 8px !important;
}


/* Prediction Button */

.stFormSubmitButton button {
    background-color: #0866F5 !important;
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
    height: 48px;
    font-weight: 700;
}


/* Metric Card */

div[data-testid="stMetric"] {
    background-color: #DCFCE7;
    border: 1px solid #BBF7D0;
    border-radius: 12px;
    padding: 20px;
}

div[data-testid="stMetricLabel"] {
    color: #166534 !important;
}

div[data-testid="stMetricValue"] {
    color: #047857 !important;
}


/* Footer */

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# 6. SESSION STATE
# =====================================================

if "prediction" not in st.session_state:
    st.session_state.prediction = None


# =====================================================
# 7. SIDEBAR
# =====================================================

with st.sidebar:

    # Center Logo

    col1, col2, col3 = st.columns([1, 3, 1])

    with col2:

        if LOGO_PATH.exists():
            st.image(str(LOGO_PATH), width=180)

    st.markdown(
        "### California House Price",
        text_alignment="center"
    )

    st.write(
        "House Price Prediction using ML 🚀"
    )

    st.divider()

    st.caption(
        "Developed using Python & Scikit-learn 💙"
    )


# =====================================================
# 8. MAIN HEADER
# =====================================================

st.title("🏡 California House Price Prediction")

st.write(
    "Enter house details to estimate the median house value."
)


# =====================================================
# 9. INPUT AND RESULT COLUMNS
# =====================================================

col1, col2 = st.columns(
    [1, 1],
    gap="large"
)


# =====================================================
# 10. HOUSE FEATURES INPUT
# =====================================================

with col1:

    st.subheader("🏠 Enter House Features")

    with st.form("house_prediction_form"):

        median_income = st.number_input(
            "Median Income (in $10k)",
            min_value=0.0,
            value=8.5,
            step=0.1
        )

        house_age = st.number_input(
            "House Age (Years)",
            min_value=0.0,
            value=25.0,
            step=1.0
        )

        average_rooms = st.number_input(
            "Average Rooms",
            min_value=0.0,
            value=6.2,
            step=0.1
        )

        average_bedrooms = st.number_input(
            "Average Bedrooms",
            min_value=0.0,
            value=3.1,
            step=0.1
        )

        population = st.number_input(
            "Population",
            min_value=0.0,
            value=1000.0,
            step=100.0
        )

        average_occupants = st.number_input(
            "Average Occupants",
            min_value=0.0,
            value=2.5,
            step=0.1
        )

        latitude = st.number_input(
            "Latitude",
            min_value=32.0,
            max_value=42.0,
            value=37.77,
            step=0.01
        )

        longitude = st.number_input(
            "Longitude",
            min_value=-125.0,
            max_value=-114.0,
            value=-122.42,
            step=0.01
        )

        predict_button = st.form_submit_button(
            "🔮 Predict House Price",
            use_container_width=True
        )


# =====================================================
# 11. PREDICTION LOGIC
# =====================================================

if predict_button:

    input_data = pd.DataFrame(
        [[
            median_income,
            house_age,
            average_rooms,
            average_bedrooms,
            population,
            average_occupants,
            latitude,
            longitude
        ]],
        columns=FEATURES
    )

    try:

        # Check Feature Count

        if (
            hasattr(model, "n_features_in_")
            and model.n_features_in_ != len(FEATURES)
        ):
            raise ValueError(
                "Input features do not match trained model."
            )

        # Feature Scaling

        scaled_data = scaler.transform(input_data)

        # Prediction

        prediction = model.predict(scaled_data)[0]

        # Convert Target into USD

        predicted_price = float(prediction) * 100000

        if pd.isna(predicted_price) or predicted_price <= 0:
            raise ValueError("Invalid predicted house price.")

        st.session_state.prediction = predicted_price

    except Exception as e:

        st.session_state.prediction = None

        st.error(f"Prediction Error: {e}")


# =====================================================
# 12. PREDICTION RESULT
# =====================================================

with col2:

    st.subheader("📊 Prediction Result")

    if st.session_state.prediction is not None:

        price = st.session_state.prediction

        st.success(
            "House Price Predicted Successfully!"
        )

        st.metric(
            label="🟢 Estimated House Price",
            value=f"${price:,.2f}"
        )

        st.caption(
            "Predicted using Multiple Linear Regression."
        )

    else:

        st.info(
            "Enter house features and click Predict House Price."
        )


# =====================================================
# 13. FOOTER
# =====================================================

st.divider()

st.caption(
    "California House Price Prediction | "
    "Python | Streamlit | Scikit-learn"
)
