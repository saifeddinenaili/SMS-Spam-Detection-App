
import streamlit as st
import os
import requests
import pandas as pd
from datetime import datetime

# ==========================================
# CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="SMS Spam Detection",
    page_icon="📩",
    layout="wide",
    initial_sidebar_state="expanded"
)

API_BASE_URL = os.getenv("API_URL", "http://127.0.0.1:8000").rstrip("/")

# ==========================================
# LIGHT THEME CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #F7F9FC;
    color: #263449;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #FFFFFF;
    border-right: 1px solid #E8EDF4;
}

[data-testid="stSidebar"] p {
    color: #64748B;
}

/* Titles */
h1, h2, h3 {
    color: #263449 !important;
    font-weight: 650 !important;
}

p {
    color: #64748B;
}

/* Metrics */
[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #E8EDF4;
    border-radius: 12px;
    padding: 18px;
}

[data-testid="stMetricLabel"] {
    color: #64748B !important;
}

[data-testid="stMetricValue"] {
    color: #3978D5 !important;
}

/* Text area */
.stTextArea textarea {
    background-color: #FFFFFF !important;
    color: #263449 !important;
    border: 1px solid #DCE4EF !important;
    border-radius: 10px !important;
    font-size: 15px !important;
}

.stTextArea textarea:focus {
    border-color: #3978D5 !important;
    box-shadow: 0 0 0 1px #3978D5 !important;
}

/* Buttons */
.stButton > button {
    background-color: #3978D5;
    color: white !important;
    border: none;
    border-radius: 8px;
    padding: 9px 20px;
    font-weight: 600;
}

.stButton > button:hover {
    background-color: #2864BC;
    border: none;
}

/* Cards */
.card {
    background: #FFFFFF;
    border: 1px solid #E8EDF4;
    border-radius: 12px;
    padding: 22px;
    margin-bottom: 15px;
}

/* Hero */
.hero {
    background: #EAF2FF;
    border: 1px solid #D8E6FC;
    border-radius: 14px;
    padding: 28px;
    margin-bottom: 25px;
}

.hero h1 {
    color: #245CA8 !important;
    font-size: 30px;
}

.hero p {
    color: #64748B;
}

/* Results */
.spam-result {
    background: #FFF1F2;
    border: 1px solid #FECDD3;
    border-radius: 12px;
    padding: 22px;
    text-align: center;
}

.ham-result {
    background: #ECFDF5;
    border: 1px solid #A7F3D0;
    border-radius: 12px;
    padding: 22px;
    text-align: center;
}

.spam-result h2 {
    color: #BE123C !important;
}

.ham-result h2 {
    color: #047857 !important;
}

/* Dividers */
hr {
    border-color: #E8EDF4;
}

#MainMenu, footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# FASTAPI CONNECTION
# ==========================================

def check_api_health():
    """Check whether the FastAPI service is reachable."""
    try:
        response = requests.get(f"{API_BASE_URL}/health", timeout=3)
        response.raise_for_status()
        return response.json().get("model_loaded", False)
    except requests.RequestException:
        return False


# ==========================================
# SESSION STATE
# ==========================================

if "history" not in st.session_state:
    st.session_state.history = []

if "last_result" not in st.session_state:
    st.session_state.last_result = None


# ==========================================
# NAVIGATION
# ==========================================

with st.sidebar:

    st.markdown(
        "<h2 style='color:#3978D5 !important;'>📩 SMS Detector</h2>",
        unsafe_allow_html=True
    )

    st.caption("Machine Learning Application")

    st.markdown("---")

    page = st.radio(
        "NAVIGATION",
        ["Dashboard", "Analysis", "History", "About"],
        label_visibility="visible"
    )

    st.markdown("---")

    if check_api_health():
        st.caption("● Prediction API connected")
    else:
        st.caption("● Prediction API unavailable")

    st.markdown(
        "<p style='font-size:12px;color:#94A3B8;'>Version 1.0</p>",
        unsafe_allow_html=True
    )


# ==========================================
# ANALYSIS FUNCTION
# ==========================================

def analyze_message(message):

    response = requests.post(
        f"{API_BASE_URL}/predict",
        json={"message": message},
        timeout=15
    )
    response.raise_for_status()
    api_result = response.json()

    prediction_text = str(api_result["prediction"]).upper()
    confidence = api_result.get("confidence")

    result = {
        "Date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "Message": message,
        "Prediction": prediction_text,
        "Confidence": (
            round(float(confidence), 2)
            if confidence is not None else "N/A"
        )
    }

    st.session_state.history.append(result)
    st.session_state.last_result = result

    return result


# ==========================================
# RESULT DISPLAY
# ==========================================

def display_result(result):

    prediction = result["Prediction"]
    confidence = result["Confidence"]

    if prediction == "SPAM":

        st.markdown("""
        <div class="spam-result">
            <h2>⚠️ SPAM MESSAGE</h2>
            <p>This message has been classified as spam.</p>
        </div>
        """, unsafe_allow_html=True)

    elif prediction == "HAM":

        st.markdown("""
        <div class="ham-result">
            <h2>✓ LEGITIMATE MESSAGE</h2>
            <p>This message appears to be legitimate.</p>
        </div>
        """, unsafe_allow_html=True)

    else:
        st.info(f"Prediction: {prediction}")

    if confidence != "N/A" and confidence is not None:
        st.markdown("#### Prediction confidence")
        st.progress(int(max(0, min(100, confidence))))
        st.write(f"Confidence: **{confidence:.2f}%**")
    else:
        st.info("Confidence score is not available for this model.")


# ==========================================
# DASHBOARD
# ==========================================

if page == "Dashboard":

    st.title("Dashboard")
    st.caption("Overview of your SMS spam detection system.")

    st.markdown("""
    <div class="hero">
        <h1>Welcome to SMS Detector</h1>
        <p>
        Analyze SMS messages and identify unwanted content
        using Machine Learning.
        </p>
    </div>
    """, unsafe_allow_html=True)

    history = st.session_state.history

    total = len(history)
    spam = sum(x["Prediction"] == "SPAM" for x in history)
    ham = sum(x["Prediction"] == "HAM" for x in history)

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Messages", total)
    col2.metric("Spam Detected", spam)
    col3.metric("Legitimate", ham)
    col4.metric(
        "Spam Rate",
        f"{spam / total * 100:.1f}%" if total else "0%"
    )

    st.markdown("---")

    left, right = st.columns([1.4, 1])

    with left:

        st.subheader("About the System")

        st.markdown("""
        <div class="card">
            <h3>Intelligent Message Classification</h3>
            <p>
            This application uses a trained Machine Learning
            model to distinguish legitimate messages from spam.
            </p>
            <br>
            <p>✓ Automated classification</p>
            <p>✓ Fast predictions</p>
            <p>✓ Message tracking</p>
            <p>✓ Interactive analysis</p>
        </div>
        """, unsafe_allow_html=True)

    with right:

        st.subheader("Message Distribution")

        if total > 0:

            chart = pd.DataFrame({
                "Type": ["SPAM", "HAM"],
                "Count": [spam, ham]
            })

            st.bar_chart(
                chart.set_index("Type")
            )

        else:
            st.info("No messages analyzed yet.")

    st.markdown("---")

    st.subheader("Quick Action")

    if st.button("Analyze a Message →"):
        st.session_state.current_page = "Analysis"
        st.rerun()


# ==========================================
# ANALYSIS
# ==========================================

elif page == "Analysis":

    st.title("SMS Analysis")
    st.caption("Enter a message to determine whether it is spam.")

    st.markdown("""
    <div class="card">
        <h3>Message Input</h3>
        <p>Paste or type the SMS message you want to analyze.</p>
    </div>
    """, unsafe_allow_html=True)

    message = st.text_area(
        "SMS Message",
        placeholder="Example: Congratulations! You have won a free prize...",
        height=160
    )

    col1, col2 = st.columns([1, 5])

    with col1:
        analyze = st.button("Analyze Message")

    with col2:
        clear = st.button("Clear")

    if clear:
        st.session_state.last_result = None
        st.rerun()

    if analyze:

        if not message.strip():
            st.warning("Please enter a message.")

        else:
            try:
                result = analyze_message(message)

                st.markdown("---")
                st.subheader("Analysis Result")

                display_result(result)

            except Exception as e:
                st.error(f"Prediction error: {e}")

    elif st.session_state.last_result is not None:

        st.markdown("---")
        st.subheader("Last Analysis")
        display_result(st.session_state.last_result)


# ==========================================
# HISTORY
# ==========================================

elif page == "History":

    st.title("Analysis History")
    st.caption("Review all messages analyzed during this session.")

    history = st.session_state.history

    if history:

        df = pd.DataFrame(history)

        spam = sum(x["Prediction"] == "SPAM" for x in history)
        ham = sum(x["Prediction"] == "HAM" for x in history)

        c1, c2, c3 = st.columns(3)

        c1.metric("Total", len(history))
        c2.metric("Spam", spam)
        c3.metric("Legitimate", ham)

        st.markdown("---")

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        csv = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "Download History CSV",
            csv,
            "sms_history.csv",
            "text/csv"
        )

        if st.button("Clear History"):
            st.session_state.history = []
            st.session_state.last_result = None
            st.rerun()

    else:
        st.info("Your analysis history is currently empty.")


# ==========================================
# ABOUT
# ==========================================

elif page == "About":

    st.title("About the Project")
    st.caption("Learn more about this Machine Learning application.")

    st.markdown("""
    <div class="hero">
        <h1>SMS Spam Detection</h1>
        <p>
        A text classification project based on
        Machine Learning and Natural Language Processing.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        <div class="card">
            <h3>Technologies Used</h3>
            <p>Python</p>
            <p>Scikit-learn</p>
            <p>TF-IDF</p>
            <p>Pandas</p>
            <p>Streamlit</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown("""
        <div class="card">
            <h3>Classification Categories</h3>
            <p>🟢 HAM — Legitimate messages</p>
            <p>🔴 SPAM — Unwanted messages</p>
            <p>Automated text classification</p>
            <p>Machine Learning prediction</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    st.subheader("Project Objective")

    st.write("""
    The main objective is to develop an intelligent system
    capable of automatically detecting spam SMS messages
    and helping users distinguish legitimate communications
    from unwanted messages.
    """)

    st.markdown("---")

    st.caption("SMS Spam Detection | Machine Learning Project | Version 1.0")
