import streamlit as st
import pandas as pd
import numpy as np
import joblib
import json
import os
import plotly.express as px

# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Refinery Reliability AI",
    page_icon="🏭",
    layout="wide"
)


# =========================================================
# CUSTOM UI THEME - INDUSTRIAL CONTROL ROOM
# =========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap');

:root {
    --ink: #17242b;
    --muted: #62747c;
    --teal: #087e8b;
    --teal-dark: #075b66;
    --mint: #dff4ef;
    --canvas: #f3f7f6;
    --line: #dce7e5;
    --white: #ffffff;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background:
        radial-gradient(circle at 92% 2%, rgba(8,126,139,0.09), transparent 25%),
        linear-gradient(180deg, #f7faf9 0%, #eff5f3 100%);
    color: var(--ink);
}

[data-testid="stHeader"] {
    background: rgba(247,250,249,0.88);
}

.block-container {
    max-width: 1440px;
    padding-top: 2.2rem;
    padding-bottom: 3rem;
}

h1, h2, h3, h4 {
    font-family: 'Space Grotesk', sans-serif !important;
    color: #172f38 !important;
    letter-spacing: -0.035em;
}

h1 { font-size: 2.25rem !important; }
h2 { font-size: 1.55rem !important; }
h3 { font-size: 1.15rem !important; }

p, li, label, .stMarkdown {
    color: #344b53;
}

.hero-panel {
    background: linear-gradient(120deg, #102f3a 0%, #075b66 58%, #07828a 100%);
    border: 1px solid rgba(255,255,255,0.14);
    border-radius: 22px;
    padding: 30px 34px;
    margin: 0 0 26px 0;
    color: #f5ffff;
    box-shadow: 0 16px 34px rgba(10,55,63,0.16);
    position: relative;
    overflow: hidden;
}
.hero-panel:after {
    content: "";
    position: absolute;
    width: 230px;
    height: 230px;
    border: 1px solid rgba(255,255,255,0.13);
    border-radius: 50%;
    right: -65px;
    top: -105px;
    box-shadow: 0 0 0 24px rgba(255,255,255,0.035),
                0 0 0 50px rgba(255,255,255,0.025);
}
.hero-kicker {
    color: #9ce7dc;
    font-size: 0.76rem;
    font-weight: 700;
    letter-spacing: 0.16em;
    text-transform: uppercase;
    margin-bottom: 9px;
}
.hero-title {
    color: #ffffff !important;
    font-family: 'Space Grotesk', sans-serif;
    font-size: 2rem;
    font-weight: 700;
    line-height: 1.16;
    margin: 0 0 10px 0;
}
.hero-subtitle {
    color: #d5eeec !important;
    font-size: 0.98rem;
    max-width: 760px;
    line-height: 1.6;
    margin: 0;
}
.section-kicker {
    color: #07808a;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    font-size: 0.72rem;
    font-weight: 700;
    margin-bottom: 3px;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #102f3a 0%, #123e48 100%);
    border-right: 1px solid #1d5962;
}
[data-testid="stSidebar"] * {
    color: #e8f4f2;
}
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #ffffff !important;
}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: #d0e5e2;
}
[data-testid="stSidebar"] [data-testid="stRadio"] label {
    background: rgba(255,255,255,0.045);
    border: 1px solid rgba(210,242,237,0.10);
    border-radius: 10px;
    padding: 8px 10px;
    margin: 3px 0;
    transition: all 0.2s ease;
}
[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: rgba(126,226,211,0.14);
    border-color: rgba(126,226,211,0.35);
}
[data-testid="stSidebar"] [data-testid="stRadio"] label p {
    color: #eaf8f5 !important;
    font-weight: 600;
}
[data-testid="stSidebar"] [data-testid="stAlert"] {
    background: rgba(135,226,206,0.12);
    border: 1px solid rgba(135,226,206,0.25);
}

[data-testid="stMetric"] {
    background: #ffffff;
    border: 1px solid var(--line);
    border-radius: 16px;
    padding: 17px 19px;
    box-shadow: 0 5px 18px rgba(21,62,66,0.045);
}
[data-testid="stMetricLabel"] {
    color: #64777d !important;
    font-size: 0.82rem !important;
    font-weight: 600 !important;
}
[data-testid="stMetricValue"] {
    color: #075b66 !important;
    font-family: 'Space Grotesk', sans-serif !important;
    font-weight: 700 !important;
}

div[data-testid="stForm"],
div[data-testid="stExpander"],
div[data-testid="stDataFrame"],
div[data-testid="stTable"] {
    background: #ffffff;
    border: 1px solid var(--line);
    border-radius: 15px;
    overflow: hidden;
}
div[data-testid="stForm"] {
    padding: 18px 20px;
}
div[data-testid="stPlotlyChart"] {
    background: #ffffff;
    border: 1px solid var(--line);
    border-radius: 16px;
    padding: 10px 10px 2px 10px;
    box-shadow: 0 5px 18px rgba(21,62,66,0.035);
    margin: 8px 0 20px 0;
}
[data-testid="stDataFrame"] {
    border-radius: 14px;
}

.stButton > button,
.stFormSubmitButton > button,
[data-testid="stDownloadButton"] > button {
    background: linear-gradient(110deg, #087e8b, #075b66);
    color: #ffffff !important;
    border: 0;
    border-radius: 10px;
    padding: 0.58rem 1.05rem;
    font-weight: 700;
    box-shadow: 0 5px 12px rgba(7,91,102,0.15);
    transition: transform 0.15s ease, box-shadow 0.15s ease;
}
.stButton > button:hover,
.stFormSubmitButton > button:hover,
[data-testid="stDownloadButton"] > button:hover {
    color: #ffffff !important;
    border: 0;
    transform: translateY(-1px);
    box-shadow: 0 8px 16px rgba(7,91,102,0.22);
}

[data-baseweb="select"] > div,
[data-baseweb="input"] > div,
[data-baseweb="textarea"] > div {
    border-radius: 9px;
    border-color: #cbdcda;
    background: #ffffff;
}
[data-baseweb="select"] > div:focus-within,
[data-baseweb="input"] > div:focus-within {
    border-color: #07808a;
    box-shadow: 0 0 0 1px #07808a;
}

[data-testid="stAlert"] {
    border-radius: 12px;
}
hr {
    border-color: #dce7e5;
}
small, .stCaption {
    color: #6b7d82 !important;
}
footer { visibility: hidden; }

@media (max-width: 768px) {
    .block-container { padding: 1.2rem 1rem 2rem 1rem; }
    .hero-panel { padding: 23px 21px; border-radius: 16px; }
    .hero-title { font-size: 1.55rem; }
    h1 { font-size: 1.75rem !important; }
}
</style>
""", unsafe_allow_html=True)


st.markdown("""
<div class="hero-panel">
    <div class="hero-kicker">Industrial intelligence • Predictive maintenance</div>
    <div class="hero-title">Operation-Driven Reliability<br>for Refineries</div>
    <p class="hero-subtitle">
        AI-based machine monitoring, early failure risk estimation,
        anomaly detection and interactive reliability analytics.
    </p>
</div>
""", unsafe_allow_html=True)

# =========================================================
# 2. LOAD SAVED MODELS AND RESULTS
# =========================================================

@st.cache_resource
def load_model():
    return joblib.load("models/random_forest_optimized.pkl")


@st.cache_resource
def load_anomaly_model():
    return joblib.load("models/isolation_forest.pkl")


@st.cache_data
def load_metrics():
    with open("outputs/final_metrics.json", "r") as file:
        return json.load(file)


@st.cache_data
def load_comparison():
    return pd.read_csv("outputs/model_comparison.csv", index_col=0)


@st.cache_data
def load_importance():
    return pd.read_csv("outputs/feature_importance.csv")


@st.cache_data
def load_confusion_matrix():
    return pd.read_csv("outputs/confusion_matrix.csv", index_col=0)


@st.cache_data
def load_dataset():
    return pd.read_csv("data/ai4i2020.csv")


required_files = [
    "models/random_forest_optimized.pkl",
    "models/isolation_forest.pkl",
    "outputs/final_metrics.json",
    "outputs/model_comparison.csv",
    "outputs/feature_importance.csv",
    "outputs/confusion_matrix.csv"
]

missing_files = [file for file in required_files if not os.path.exists(file)]

if missing_files:
    st.error("Some required model/result files are missing:")
    for file in missing_files:
        st.write("- " + file)
    st.info("Run advanced_analysis.py to generate these files, then upload them to GitHub.")
    st.stop()

try:
    model = load_model()
    anomaly_model = load_anomaly_model()
    metrics = load_metrics()
    comparison = load_comparison()
    importance = load_importance()
    cm = load_confusion_matrix()
except Exception as error:
    st.error(f"Unable to load the saved model or result files: {error}")
    st.stop()

threshold = float(metrics["Threshold"])

# =========================================================
# 3. SIDEBAR NAVIGATION
# =========================================================

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Choose Dashboard Section",
    [
        "Overview",
        "Early Failure Prediction",
        "Model Performance",
        "Anomaly Detection",
        "Feature Importance",
        "Batch Prediction",
        "Data Visualization"
    ]
)

st.sidebar.divider()
st.sidebar.success("Trained model loaded successfully")
st.sidebar.write(f"Prediction threshold: {threshold:.4f}")

# =========================================================
# 4. OVERVIEW
# =========================================================

if page == "Overview":

    st.markdown('<div class="section-kicker">Dashboard overview</div>', unsafe_allow_html=True)
    st.header("System Performance")
    st.write(
        "These metrics are loaded from the saved test evaluation. "
        "The model is not retrained when the dashboard is opened."
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Accuracy", f"{metrics['Accuracy'] * 100:.2f}%")
    col2.metric("Precision", f"{metrics['Precision'] * 100:.2f}%")
    col3.metric("Recall", f"{metrics['Recall'] * 100:.2f}%")
    col4.metric("F1 Score", f"{metrics['F1 Score'] * 100:.2f}%")

    col5, col6 = st.columns(2)
    col5.metric("ROC-AUC", f"{metrics['ROC AUC'] * 100:.2f}%")
    col6.metric("Prediction Threshold", f"{threshold:.4f}")

    st.divider()
    st.subheader("Model Comparison")

    comparison_percent = comparison * 100
    st.dataframe(comparison_percent.round(2), use_container_width=True)

    chart_columns = [
        column for column in ["Accuracy", "Precision", "Recall", "F1 Score"]
        if column in comparison_percent.columns
    ]
    if chart_columns:
        st.bar_chart(comparison_percent[chart_columns])

    st.info(
        "The metrics are calculated using the held-out test dataset. "
        "The selected Random Forest threshold was determined using the validation dataset."
    )

    st.caption(
        "Dataset: UCI AI4I 2020 Predictive Maintenance Dataset. "
        "This is a refinery-oriented academic prototype, not a live refinery system."
    )

# =========================================================
# 5. EARLY FAILURE PREDICTION
# =========================================================

elif page == "Early Failure Prediction":

    st.markdown('<div class="section-kicker">Live assessment</div>', unsafe_allow_html=True)
    st.header("🏭 Machine Failure Prediction")
    st.write("Enter the current operating parameters of the machine.")

    with st.form("machine_prediction_form"):

        col1, col2 = st.columns(2)

        with col1:
            machine_type = st.selectbox("Machine Type", ["L", "M", "H"])
            air_temp = st.number_input("Air Temperature [K]", value=300.0)
            process_temp = st.number_input("Process Temperature [K]", value=310.0)

        with col2:
            rotational_speed = st.number_input("Rotational Speed [rpm]", value=1500)
            torque = st.number_input("Torque [Nm]", value=40.0)
            tool_wear = st.number_input("Tool Wear [min]", value=100)

        submitted = st.form_submit_button(
            "🔍 Predict Machine Failure",
            use_container_width=True
        )

    if submitted:

        new_machine = pd.DataFrame([{
            "Type": machine_type,
            "Air temperature [K]": air_temp,
            "Process temperature [K]": process_temp,
            "Rotational speed [rpm]": rotational_speed,
            "Torque [Nm]": torque,
            "Tool wear [min]": tool_wear
        }])

        probability = model.predict_proba(new_machine)[0][1]
        prediction = int(probability >= threshold)
        health_score = (1 - probability) * 100

        risk = (
            "HIGH" if probability >= 0.60
            else "MEDIUM" if probability >= 0.30
            else "LOW"
        )

        st.subheader("Prediction Result")
        col1, col2, col3 = st.columns(3)
        col1.metric("Failure Probability", f"{probability * 100:.2f}%")
        col2.metric("Machine Health Score", f"{health_score:.2f}/100")
        col3.metric("Risk Level", risk)

        if prediction == 1:
            st.error("⚠️ The model predicts a possible failure. Machine inspection is recommended.")
        else:
            st.success("✅ The model does not predict failure at the selected decision threshold.")

        st.dataframe(new_machine, use_container_width=True)
        st.caption(
            "This is a model-based risk estimate, not a guarantee of failure "
            "or an estimate of the exact time remaining before breakdown."
        )

# =========================================================
# 6. MODEL PERFORMANCE
# =========================================================

elif page == "Model Performance":

    st.markdown('<div class="section-kicker">Model diagnostics</div>', unsafe_allow_html=True)
    st.header("📊 Model Performance Evaluation")
    st.subheader("Comparison of Machine Learning Models")

    st.dataframe((comparison * 100).round(2), use_container_width=True)

    chart_columns = [
        column for column in ["Accuracy", "Precision", "Recall", "F1 Score"]
        if column in comparison.columns
    ]
    if chart_columns:
        st.bar_chart(comparison[chart_columns] * 100)

    st.divider()
    st.subheader("Final Random Forest Test Metrics")

    col1, col2, col3 = st.columns(3)
    col1.metric("Accuracy", f"{metrics['Accuracy'] * 100:.2f}%")
    col2.metric("Recall", f"{metrics['Recall'] * 100:.2f}%")
    col3.metric("ROC-AUC", f"{metrics['ROC AUC'] * 100:.2f}%")

    st.divider()
    st.subheader("Confusion Matrix")
    st.dataframe(cm, use_container_width=True)

    st.write("""
    - **True Negative:** Normal machine correctly predicted.
    - **False Positive:** Normal machine incorrectly flagged.
    - **False Negative:** Actual failure missed by the model.
    - **True Positive:** Failure correctly detected.
    """)

    st.caption(
        "A higher recall means the model detects more of the actual failure cases. "
        "False negatives should be checked carefully."
    )

# =========================================================
# 7. ANOMALY DETECTION
# =========================================================

elif page == "Anomaly Detection":

    st.markdown('<div class="section-kicker">Unusual pattern monitoring</div>', unsafe_allow_html=True)
    st.header("🔍 Machine Anomaly Detection")
    st.write(
        "Isolation Forest identifies unusual combinations of machine operating parameters."
    )

    with st.form("anomaly_form"):

        col1, col2 = st.columns(2)

        with col1:
            a_type = st.selectbox("Machine Type", ["L", "M", "H"], key="a_type")
            a_air = st.number_input("Air Temperature (K)", value=300.0, key="a_air")
            a_process = st.number_input(
                "Process Temperature (K)", value=310.0, key="a_process"
            )

        with col2:
            a_speed = st.number_input(
                "Rotational Speed (rpm)", value=1500, key="a_speed"
            )
            a_torque = st.number_input("Torque (Nm)", value=40.0, key="a_torque")
            a_wear = st.number_input("Tool Wear (minutes)", value=100, key="a_wear")

        check = st.form_submit_button(
            "CHECK MACHINE ANOMALY",
            use_container_width=True
        )

    if check:

        anomaly_data = pd.DataFrame([{
            "Type": a_type,
            "Air temperature [K]": a_air,
            "Process temperature [K]": a_process,
            "Rotational speed [rpm]": a_speed,
            "Torque [Nm]": a_torque,
            "Tool wear [min]": a_wear
        }])

        try:
            preprocessor = model.named_steps["preprocessor"]
            transformed = preprocessor.transform(anomaly_data)
            anomaly_result = anomaly_model.predict(transformed)[0]

            if anomaly_result == -1:
                st.error("⚠️ Unusual operating pattern detected!")
                st.write(
                    "The entered machine parameters differ from the normal "
                    "patterns learned by the anomaly model."
                )
            else:
                st.success("No unusual operating pattern detected.")

        except Exception as error:
            st.error(f"Anomaly detection could not be completed: {error}")

        st.caption("An anomaly does not automatically mean machine failure.")

# =========================================================
# 8. FEATURE IMPORTANCE
# =========================================================

elif page == "Feature Importance":

    st.markdown('<div class="section-kicker">Model interpretation</div>', unsafe_allow_html=True)
    st.header("⚙️ Important Machine Parameters")
    st.write(
        "This section shows which input features contribute most "
        "to the Random Forest model's predictions."
    )

    st.subheader("Feature Importance Graph")

    if {"Feature", "Importance"}.issubset(importance.columns):
        feature_chart = importance.sort_values("Importance", ascending=True)
        fig = px.bar(
            feature_chart,
            x="Importance",
            y="Feature",
            orientation="h",
            title="Random Forest Feature Importance"
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("The feature importance file does not contain the expected columns.")

    st.subheader("Feature Importance Values")
    st.dataframe(importance, use_container_width=True)

    st.caption(
        "Feature importance describes model behaviour; it does not establish "
        "that a parameter causes machine failure."
    )

# =========================================================
# 9. BATCH PREDICTION
# =========================================================

elif page == "Batch Prediction":

    st.markdown('<div class="section-kicker">Multiple equipment assessment</div>', unsafe_allow_html=True)
    st.header("📁 Batch Machine Failure Prediction")
    st.write(
        "Upload a CSV file containing machine operating parameters "
        "to predict risk for multiple records."
    )

    uploaded_file = st.file_uploader(
        "Upload machine data CSV",
        type=["csv"]
    )

    if uploaded_file is not None:

        batch_data = pd.read_csv(uploaded_file)

        required_columns = [
            "Type",
            "Air temperature [K]",
            "Process temperature [K]",
            "Rotational speed [rpm]",
            "Torque [Nm]",
            "Tool wear [min]"
        ]

        missing = [column for column in required_columns if column not in batch_data.columns]

        if missing:
            st.error("Missing columns: " + ", ".join(missing))
        else:
            try:
                probabilities = model.predict_proba(
                    batch_data[required_columns]
                )[:, 1]

                predictions = (probabilities >= threshold).astype(int)

                output = batch_data.copy()
                output["Failure Probability (%)"] = (probabilities * 100).round(2)
                output["Predicted Failure"] = predictions
                output["Health Score"] = ((1 - probabilities) * 100).round(2)
                output["Risk Level"] = np.where(
                    probabilities < 0.30,
                    "LOW",
                    np.where(probabilities < 0.60, "MEDIUM", "HIGH")
                )

                st.success("Predictions generated successfully!")
                st.dataframe(output, use_container_width=True)

                st.metric(
                    "High-risk predictions",
                    int((output["Risk Level"] == "HIGH").sum())
                )

                st.download_button(
                    "Download Batch Prediction Report",
                    data=output.to_csv(index=False).encode("utf-8"),
                    file_name="batch_machine_predictions.csv",
                    mime="text/csv"
                )

            except Exception as error:
                st.error(f"Batch prediction failed: {error}")

# =========================================================
# 10. DATA VISUALIZATION - NEW FUNCTIONALITY
# =========================================================

elif page == "Data Visualization":

    st.markdown('<div class="section-kicker">Sensor analytics and reliability patterns</div>', unsafe_allow_html=True)
    st.header("📈 Machine Reliability Data Visualization")
    st.write(
        "Explore machine operating conditions, failure patterns, "
        "and relationships between sensor parameters."
    )

    dataset_path = "data/ai4i2020.csv"

    if not os.path.exists(dataset_path):
        st.error(
            "Dataset file not found. Upload ai4i2020.csv inside the data folder "
            "in your GitHub repository."
        )
        st.stop()

    try:
        df = load_dataset()
    except Exception as error:
        st.error(f"Unable to load dataset: {error}")
        st.stop()

    expected_columns = [
        "Type",
        "Air temperature [K]",
        "Process temperature [K]",
        "Rotational speed [rpm]",
        "Torque [Nm]",
        "Tool wear [min]",
        "Machine failure",
        "TWF",
        "HDF",
        "PWF",
        "OSF",
        "RNF"
    ]

    missing_columns = [column for column in expected_columns if column not in df.columns]
    if missing_columns:
        st.error("Dataset is missing columns: " + ", ".join(missing_columns))
        st.stop()

    st.sidebar.subheader("Visualization Filters")

    available_types = sorted(df["Type"].dropna().unique().tolist())
    selected_types = st.sidebar.multiselect(
        "Machine Type",
        options=available_types,
        default=available_types,
        key="visualization_machine_types"
    )

    status_choice = st.sidebar.selectbox(
        "Failure Status",
        ["All", "Normal", "Failed"],
        key="visualization_failure_status"
    )

    filtered_df = df[df["Type"].isin(selected_types)].copy()

    if status_choice == "Normal":
        filtered_df = filtered_df[filtered_df["Machine failure"] == 0]
    elif status_choice == "Failed":
        filtered_df = filtered_df[filtered_df["Machine failure"] == 1]

    if filtered_df.empty:
        st.warning("No records match the selected filters. Change the filters to view charts.")
    else:
        total_records = len(filtered_df)
        failed_records = int(filtered_df["Machine failure"].sum())
        normal_records = total_records - failed_records
        failure_rate = (failed_records / total_records) * 100

        k1, k2, k3, k4 = st.columns(4)
        k1.metric("Total Records", f"{total_records:,}")
        k2.metric("Normal Records", f"{normal_records:,}")
        k3.metric("Failure Records", f"{failed_records:,}")
        k4.metric("Failure Rate", f"{failure_rate:.2f}%")

        st.divider()

        # Chart 1: Normal and failed records
        st.subheader("1. Machine Failure Distribution")
        failure_data = (
            filtered_df["Machine failure"]
            .value_counts()
            .reindex([0, 1], fill_value=0)
            .rename_axis("Failure Status")
            .reset_index(name="Number of Records")
        )
        failure_data["Failure Status"] = failure_data["Failure Status"].map(
            {0: "Normal", 1: "Failed"}
        )

        fig1 = px.pie(
            failure_data,
            names="Failure Status",
            values="Number of Records",
            hole=0.4,
            title="Normal vs Failed Machine Records"
        )
        st.plotly_chart(fig1, use_container_width=True)

        # Chart 2: Temperature relationship
        st.subheader("2. Air Temperature vs Process Temperature")
        fig2 = px.scatter(
            filtered_df,
            x="Air temperature [K]",
            y="Process temperature [K]",
            color=filtered_df["Machine failure"].map({0: "Normal", 1: "Failed"}),
            hover_data=["Type", "Rotational speed [rpm]", "Torque [Nm]"],
            labels={"color": "Machine Status"},
            title="Temperature Relationship by Machine Status",
            opacity=0.65
        )
        st.plotly_chart(fig2, use_container_width=True)

        # Chart 3: Rotational speed and torque
        st.subheader("3. Rotational Speed vs Torque")
        fig3 = px.scatter(
            filtered_df,
            x="Rotational speed [rpm]",
            y="Torque [Nm]",
            color=filtered_df["Machine failure"].map({0: "Normal", 1: "Failed"}),
            hover_data=["Type", "Tool wear [min]"],
            labels={"color": "Machine Status"},
            title="Operating Pattern: Speed and Torque",
            opacity=0.65
        )
        st.plotly_chart(fig3, use_container_width=True)

        # Chart 4: Tool wear comparison
        st.subheader("4. Tool Wear Analysis")
        fig4 = px.box(
            filtered_df,
            x=filtered_df["Machine failure"].map({0: "Normal", 1: "Failed"}),
            y="Tool wear [min]",
            color=filtered_df["Machine failure"].map({0: "Normal", 1: "Failed"}),
            labels={"x": "Machine Status", "color": "Machine Status"},
            title="Tool Wear Distribution by Machine Status"
        )
        st.plotly_chart(fig4, use_container_width=True)

        # Chart 5: Failure mode occurrences
        st.subheader("5. Failure Mode Analysis")
        failure_mode_columns = ["TWF", "HDF", "PWF", "OSF", "RNF"]
        failure_mode_data = (
            filtered_df[failure_mode_columns]
            .sum()
            .reset_index()
        )
        failure_mode_data.columns = ["Failure Mode", "Occurrences"]

        fig5 = px.bar(
            failure_mode_data,
            x="Failure Mode",
            y="Occurrences",
            text="Occurrences",
            title="Occurrences of Different Failure Modes"
        )
        st.plotly_chart(fig5, use_container_width=True)

        # Chart 6: Failure rate by machine type
        st.subheader("6. Failure Rate by Machine Type")
        type_data = (
            filtered_df.groupby("Type")["Machine failure"]
            .mean()
            .mul(100)
            .reset_index()
        )
        type_data.columns = ["Machine Type", "Failure Rate (%)"]

        fig6 = px.bar(
            type_data,
            x="Machine Type",
            y="Failure Rate (%)",
            text_auto=".2f",
            title="Failure Rate Across Machine Types"
        )
        st.plotly_chart(fig6, use_container_width=True)

        # Chart 7: Selectable sensor distribution
        st.subheader("7. Operating Parameter Distribution")
        selected_parameter = st.selectbox(
            "Select a machine parameter",
            [
                "Air temperature [K]",
                "Process temperature [K]",
                "Rotational speed [rpm]",
                "Torque [Nm]",
                "Tool wear [min]"
            ]
        )

        fig7 = px.histogram(
            filtered_df,
            x=selected_parameter,
            color=filtered_df["Machine failure"].map({0: "Normal", 1: "Failed"}),
            marginal="box",
            labels={"color": "Machine Status"},
            title=f"Distribution of {selected_parameter}"
        )
        st.plotly_chart(fig7, use_container_width=True)

        # Chart 8: Correlation heatmap
        st.subheader("8. Correlation Heatmap")
        numeric_columns = [
            "Air temperature [K]",
            "Process temperature [K]",
            "Rotational speed [rpm]",
            "Torque [Nm]",
            "Tool wear [min]",
            "Machine failure"
        ]
        correlation = filtered_df[numeric_columns].corr()

        fig8 = px.imshow(
            correlation,
            text_auto=".2f",
            aspect="auto",
            color_continuous_scale="RdBu_r",
            zmin=-1,
            zmax=1,
            title="Correlation Between Machine Parameters"
        )
        st.plotly_chart(fig8, use_container_width=True)

        # Filtered records and CSV download
        st.subheader("9. Filtered Dataset")
        st.dataframe(filtered_df.head(200), use_container_width=True)

        st.download_button(
            "Download Filtered Dataset",
            data=filtered_df.to_csv(index=False).encode("utf-8"),
            file_name="filtered_machine_data.csv",
            mime="text/csv"
        )

        st.caption(
            "Visualizations are based on the UCI AI4I 2020 dataset. "
            "Correlation and association in these charts do not prove causation."
        )

# =========================================================
# 11. FOOTER
# =========================================================

st.divider()
st.caption(
    "Operation-Driven Reliability for Refineries | "
    "Academic Machine Learning Project"
)
