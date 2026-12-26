
import os
import streamlit as st
import requests

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Credit Card Fraud Detection",
    page_icon="💳",
    layout="wide",
    initial_sidebar_state="expanded"
)

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000").rstrip("/")

# --------------------------------------------------
# CUSTOM STYLING
# --------------------------------------------------

st.markdown("""
<style>
.main-title {
    font-size: 2.3rem;
    font-weight: 750;
    margin-bottom: 0;
}

.subtitle {
    color: #9CA3AF;
    font-size: 1rem;
    margin-top: 5px;
}
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# API HEALTH CHECK
# --------------------------------------------------

def check_api_health():
    try:
        response = requests.get(
            f"{API_URL}/health",
            timeout=5
        )

        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException:
        return None


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.title("💳 FraudGuard")
    st.caption("Advanced Fraud Detection System")

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "Dashboard",
            "Transaction Prediction",
            "About Project"
        ]
    )

    st.divider()

    st.markdown("### Model Information")
    st.write("**Model:** XGBoost")
    st.write("**Threshold:** 0.60")
    st.write("**Backend:** FastAPI")

    st.divider()

    if st.button("🔄 Refresh API Status", use_container_width=True):
        st.rerun()

    st.caption("Day 11 | ML Engineering Project")


# --------------------------------------------------
# DASHBOARD HEADER
# --------------------------------------------------

st.markdown(
    '<p class="main-title">Credit Card Fraud Detection</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">'
    'An intelligent machine learning system for identifying '
    'potentially fraudulent credit card transactions.'
    '</p>',
    unsafe_allow_html=True
)

st.divider()


# --------------------------------------------------
# FETCH BACKEND HEALTH
# --------------------------------------------------

health = check_api_health()


# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------

if page == "Dashboard":

    st.subheader("System Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Selected Model", "XGBoost")

    with col2:
        st.metric("Decision Threshold", "0.60")

    with col3:
        st.metric("Input Features", "30")

    st.divider()

    st.subheader("System Health")

    if health is None:

        st.error(
            "FastAPI backend is unavailable. "
            "Please start the backend server."
        )

    else:

        status_columns = st.columns(3)

        components = [
            ("FastAPI", health.get("api", "unknown")),
            ("PostgreSQL", health.get("database", "unknown")),
            ("XGBoost Model", health.get("model", "unknown"))
        ]

        for column, (name, status) in zip(
            status_columns,
            components
        ):

            with column:

                if status == "healthy":
                    st.success(f"🟢 {name}: Healthy")
                else:
                    st.error(f"🔴 {name}: Unavailable")

        if health.get("status") != "healthy":
            st.warning("System is operating in degraded mode.")

    st.divider()

    st.subheader("Prediction Workspace")

    st.info(
        "Navigate to Transaction Prediction "
        "to analyze a transaction."
    )


# --------------------------------------------------
# TRANSACTION PREDICTION PAGE
# --------------------------------------------------

elif page == "Transaction Prediction":

    st.subheader("Transaction Prediction")

    st.write(
        "Enter transaction details to check "
        "whether the transaction is potentially fraudulent."
    )

    st.info(
        "All 30 numeric features are required. "
        "V1–V28 are PCA-transformed features."
    )

    if health is None:
        st.error("FastAPI backend is unavailable.")
        st.stop()

    with st.form("transaction_form"):

        st.subheader("Transaction Details")

        col1, col2 = st.columns(2)

        with col1:
            time_value = st.number_input(
                "Transaction Time",
                min_value=0.0,
                value=0.0,
                format="%.6f"
            )

        with col2:
            amount_value = st.number_input(
                "Transaction Amount",
                min_value=0.0,
                value=0.0,
                format="%.6f"
            )

        st.divider()

        st.subheader("PCA Features")

        features = {}
        feature_columns = st.columns(3)

        for i in range(1, 29):

            with feature_columns[(i - 1) % 3]:

                features[f"V{i}"] = st.number_input(
                    f"V{i}",
                    value=0.0,
                    format="%.6f",
                    key=f"feature_V{i}"
                )

        submitted = st.form_submit_button(
            "Predict Transaction",
            use_container_width=True
        )

    # --------------------------------------------------
    # PREDICTION REQUEST
    # --------------------------------------------------

    if submitted:

        transaction_data = {
            "Time": float(time_value),
            **features,
            "Amount": float(amount_value)
        }

        try:

            response = requests.post(
                f"{API_URL}/predict",
                json=transaction_data,
                timeout=30
            )

            if response.status_code == 200:

                result = response.json()

                st.divider()
                st.subheader("Prediction Result")

                probability = result["fraud_probability"]
                predicted_class = result["predicted_class"]

                if predicted_class == 1:
                    st.error("⚠️ Potential Fraudulent Transaction")
                else:
                    st.success("✅ Legitimate Transaction")

                col1, col2 = st.columns(2)

                with col1:
                    st.metric(
                        "Fraud Probability",
                        f"{probability:.4%}"
                    )

                with col2:
                    st.metric(
                        "Decision Threshold",
                        f"{result['threshold']:.2f}"
                    )

                st.write("**Prediction:**", result["prediction"])
                st.write("**Transaction ID:**", result["transaction_id"])
                st.write("**Prediction ID:**", result["prediction_id"])

                st.caption(
                    f"Model used: {result['model']}"
                )

            else:

                st.error(
                    f"API Error ({response.status_code})"
                )

                try:
                    st.json(response.json())
                except ValueError:
                    st.write(response.text)

        except requests.exceptions.Timeout:
            st.error("Prediction request timed out.")

        except requests.exceptions.ConnectionError:
            st.error("Could not connect to FastAPI backend.")

        except requests.exceptions.RequestException as e:
            st.error(f"Request failed: {e}")

        except (KeyError, ValueError) as e:
            st.error(f"Invalid API response: {e}")


# --------------------------------------------------
# ABOUT PROJECT
# --------------------------------------------------

elif page == "About Project":

    st.subheader("About This Project")

    st.write("""
    This project uses an advanced XGBoost classification
    model to identify potentially fraudulent credit card
    transactions.

    **Technology Stack**

    - Python 3.14
    - XGBoost
    - Scikit-learn
    - FastAPI
    - Streamlit
    - PostgreSQL

    **Model Configuration**

    - Selected Model: XGBoost
    - Decision Threshold: 0.60
    - Business Priority: Precision while maintaining
      reasonable recall.
    """)
