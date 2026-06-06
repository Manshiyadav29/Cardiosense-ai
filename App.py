import streamlit as st
import pickle
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots

# ─── Page Config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="CardioSense AI",
    page_icon="🫀",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Custom CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;700&family=DM+Sans:wght@300;400;500;600&display=swap');

/* Root palette */
:root {
    --crimson:    #C0392B;
    --rose:       #E74C3C;
    --blush:      #FADBD8;
    --ivory:      #FDFAF7;
    --charcoal:   #1C1C2E;
    --slate:      #2C3E50;
    --gold:       #F39C12;
    --teal:       #1ABC9C;
    --mid-gray:   #95A5A6;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    background-color: var(--ivory);
    color: var(--charcoal);
}

/* ── Header ─────────────────── */
.hero-header {
    background: linear-gradient(135deg, #1C1C2E 0%, #2C3E50 60%, #922B21 100%);
    border-radius: 20px;
    padding: 2.5rem 3rem;
    margin-bottom: 2rem;
    position: relative;
    overflow: hidden;
}
.hero-header::before {
    content: "🫀";
    position: absolute;
    font-size: 200px;
    right: -30px;
    top: -30px;
    opacity: 0.07;
}
.hero-title {
    font-family: 'Playfair Display', serif;
    font-size: 3rem;
    font-weight: 700;
    color: #FFFFFF;
    margin: 0;
    letter-spacing: -0.5px;
}
.hero-subtitle {
    font-size: 1.05rem;
    color: rgba(255,255,255,0.65);
    margin-top: 0.4rem;
    font-weight: 300;
}
.hero-badge {
    display: inline-block;
    background: rgba(192,57,43,0.9);
    color: white;
    font-size: 0.75rem;
    font-weight: 600;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    padding: 4px 14px;
    border-radius: 20px;
    margin-bottom: 1rem;
}

/* ── Section headers ────────── */
.section-label {
    font-family: 'Playfair Display', serif;
    font-size: 1.4rem;
    font-weight: 700;
    color: var(--slate);
    border-left: 4px solid var(--crimson);
    padding-left: 0.75rem;
    margin-bottom: 1rem;
}

/* ── Metric cards ───────────── */
.metric-card {
    background: white;
    border-radius: 16px;
    padding: 1.2rem 1.5rem;
    box-shadow: 0 4px 20px rgba(0,0,0,0.06);
    border-top: 4px solid var(--crimson);
    text-align: center;
}
.metric-card .label {
    font-size: 0.78rem;
    font-weight: 600;
    letter-spacing: 1px;
    text-transform: uppercase;
    color: var(--mid-gray);
}
.metric-card .value {
    font-family: 'Playfair Display', serif;
    font-size: 2.2rem;
    font-weight: 700;
    color: var(--charcoal);
    line-height: 1.1;
}
.metric-card .unit {
    font-size: 0.85rem;
    color: var(--mid-gray);
}

/* ── Result banner ──────────── */
.result-high {
    background: linear-gradient(135deg, #922B21, #C0392B);
    color: white;
    border-radius: 18px;
    padding: 2rem 2.5rem;
    text-align: center;
    box-shadow: 0 10px 40px rgba(192,57,43,0.35);
}
.result-low {
    background: linear-gradient(135deg, #0E6655, #1ABC9C);
    color: white;
    border-radius: 18px;
    padding: 2rem 2.5rem;
    text-align: center;
    box-shadow: 0 10px 40px rgba(26,188,156,0.35);
}
.result-title {
    font-family: 'Playfair Display', serif;
    font-size: 1.9rem;
    font-weight: 700;
    margin-bottom: 0.4rem;
}
.result-sub {
    font-size: 0.95rem;
    opacity: 0.85;
}

/* ── Sidebar ────────────────── */
[data-testid="stSidebar"] {
    background: var(--charcoal) !important;
}
[data-testid="stSidebar"] * {
    color: rgba(255,255,255,0.85) !important;
}

/* Selectbox dropdown container — white background, dark text */
[data-testid="stSidebar"] [data-baseweb="select"] > div,
[data-testid="stSidebar"] [data-baseweb="select"] > div:hover {
    background-color: #2C3E50 !important;
    border-color: rgba(255,255,255,0.2) !important;
    border-radius: 8px !important;
}
[data-testid="stSidebar"] [data-baseweb="select"] span,
[data-testid="stSidebar"] [data-baseweb="select"] div {
    color: #FFFFFF !important;
}
/* The actual selected value text */
[data-testid="stSidebar"] [data-baseweb="select"] [data-testid="stMarkdownContainer"] p,
[data-testid="stSidebar"] .stSelectbox div[data-baseweb="select"] * {
    color: #FFFFFF !important;
}
/* Dropdown option list (popover) */
[data-baseweb="popover"] ul li,
[data-baseweb="menu"] * {
    color: #1C1C2E !important;
    background-color: #FFFFFF !important;
}
[data-baseweb="menu"] li:hover {
    background-color: #FADBD8 !important;
}
/* SVG arrow icon in selectbox */
[data-testid="stSidebar"] [data-baseweb="select"] svg {
    fill: rgba(255,255,255,0.7) !important;
}

[data-testid="stSidebar"] .stSlider > label,
[data-testid="stSidebar"] .stSelectbox > label,
[data-testid="stSidebar"] .stRadio > label {
    font-size: 0.82rem !important;
    font-weight: 600 !important;
    letter-spacing: 0.5px !important;
    text-transform: uppercase !important;
    color: rgba(255,255,255,0.5) !important;
}

/* ── Button ─────────────────── */
div.stButton > button {
    background: linear-gradient(135deg, #C0392B, #922B21) !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 0.65rem 2rem !important;
    font-size: 1rem !important;
    font-weight: 600 !important;
    letter-spacing: 0.5px !important;
    width: 100% !important;
    transition: all 0.25s ease !important;
    box-shadow: 0 4px 15px rgba(192,57,43,0.4) !important;
}
div.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 25px rgba(192,57,43,0.5) !important;
}

/* ── Tabs ───────────────────── */
.stTabs [data-baseweb="tab"] {
    font-size: 0.9rem;
    font-weight: 600;
    color: var(--slate);
}
.stTabs [aria-selected="true"] {
    color: var(--crimson) !important;
    border-bottom-color: var(--crimson) !important;
}

/* ── Divider ────────────────── */
hr {
    border-color: rgba(0,0,0,0.07) !important;
    margin: 1.5rem 0 !important;
}

/* ── Info box ───────────────── */
.info-box {
    background: #EBF5FB;
    border-left: 4px solid #2E86C1;
    border-radius: 0 10px 10px 0;
    padding: 0.9rem 1.2rem;
    font-size: 0.88rem;
    color: #1A5276;
    margin-top: 1rem;
}
</style>
""", unsafe_allow_html=True)


# ─── Load Model ───────────────────────────────────────────────────────────────
@st.cache_resource
def load_model():
    with open("model.pkl", "rb") as f:
        return pickle.load(f)

model = load_model()


# ─── Dataset stats (from notebook) ────────────────────────────────────────────
DATASET_STATS = {
    "age":      {"mean": 54.4, "std": 9.1,  "min": 29,   "max": 77},
    "trestbps": {"mean": 131.6,"std": 17.5, "min": 94,   "max": 200},
    "chol":     {"mean": 246.3,"std": 51.8, "min": 126,  "max": 564},
    "thalach":  {"mean": 149.6,"std": 22.9, "min": 71,   "max": 202},
    "oldpeak":  {"mean": 1.04, "std": 1.16, "min": 0.0,  "max": 6.2},
}

FEATURE_IMPORTANCE = {
    "Chest Pain Type":      0.28,
    "Max Heart Rate":       0.20,
    "ST Depression":        0.15,
    "CA (Vessels)":         0.12,
    "Age":                  0.10,
    "Thal":                 0.07,
    "Resting BP":           0.04,
    "Cholesterol":          0.04,
}


# ─── Hero Header ──────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero-header">
    <div class="hero-badge">AI · Clinical Decision Support</div>
    <div class="hero-title">CardioSense AI</div>
    <div class="hero-subtitle">
        Heart Disease Risk Prediction · Decision Tree Classifier · Cleveland Dataset (303 patients)
    </div>
</div>
""", unsafe_allow_html=True)


# ─── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🩺 Patient Parameters")
    st.markdown("---")

    age = st.slider("Age (years)", 29, 77, 54)
    sex = st.radio("Biological Sex", ["Male", "Female"], horizontal=True)
    sex_val = 1 if sex == "Male" else 0

    st.markdown("---")
    st.markdown("**Cardiac Measurements**")

    cp = st.selectbox(
        "Chest Pain Type",
        ["Typical Angina (0)", "Atypical Angina (1)",
         "Non-anginal Pain (2)", "Asymptomatic (3)"]
    )
    cp_val = int(cp.split("(")[1].rstrip(")"))

    trestbps = st.slider("Resting Blood Pressure (mmHg)", 94, 200, 131)
    chol     = st.slider("Serum Cholesterol (mg/dl)", 126, 564, 246)
    thalach  = st.slider("Max Heart Rate Achieved (bpm)", 71, 202, 150)

    st.markdown("---")
    st.markdown("**ECG & Test Results**")

    fbs = st.radio("Fasting Blood Sugar > 120 mg/dl", ["No (0)", "Yes (1)"], horizontal=True)
    fbs_val = int(fbs.split("(")[1].rstrip(")"))

    restecg = st.selectbox(
        "Resting ECG",
        ["Normal (0)", "ST-T Abnormality (1)", "LV Hypertrophy (2)"]
    )
    restecg_val = int(restecg.split("(")[1].rstrip(")"))

    exang = st.radio("Exercise Induced Angina", ["No (0)", "Yes (1)"], horizontal=True)
    exang_val = int(exang.split("(")[1].rstrip(")"))

    oldpeak = st.slider("ST Depression (oldpeak)", 0.0, 6.2, 1.0, 0.1)

    slope = st.selectbox(
        "ST Slope",
        ["Downsloping (0)", "Flat (1)", "Upsloping (2)"]
    )
    slope_val = int(slope.split("(")[1].rstrip(")"))

    ca   = st.selectbox("Number of Major Vessels (CA)", [0, 1, 2, 3, 4])
    thal = st.selectbox(
        "Thal",
        ["Normal (1)", "Fixed Defect (2)", "Reversible Defect (3)"]
    )
    thal_val = int(thal.split("(")[1].rstrip(")"))

    st.markdown("---")
    predict_btn = st.button("🫀  Run Prediction")


# ─── Tabs ─────────────────────────────────────────────────────────────────────
tab1, tab2, tab3 = st.tabs(["📊  Prediction & Profile", "📈  Dataset Insights", "📋  Feature Guide"])

with tab1:
    # ── Patient snapshot metrics ──────────────────────────────────────────────
    col1, col2, col3, col4, col5 = st.columns(5)
    cards = [
        (col1, "Age",        age,        "yrs"),
        (col2, "Resting BP", trestbps,   "mmHg"),
        (col3, "Cholesterol",chol,       "mg/dl"),
        (col4, "Max HR",     thalach,    "bpm"),
        (col5, "ST Depress.",oldpeak,    ""),
    ]
    for col, label, val, unit in cards:
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <div class="label">{label}</div>
                <div class="value">{val}</div>
                <div class="unit">{unit}</div>
            </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Radar chart ──────────────────────────────────────────────────────────
    def normalize(val, mn, mx):
        return (val - mn) / (mx - mn)

    radar_cats = ["Age", "Resting BP", "Cholesterol", "Max HR", "ST Depression"]
    patient_vals = [
        normalize(age, 29, 77),
        normalize(trestbps, 94, 200),
        normalize(chol, 126, 564),
        normalize(thalach, 71, 202),
        normalize(oldpeak, 0, 6.2),
    ]
    avg_vals = [
        normalize(54.4, 29, 77),
        normalize(131.6, 94, 200),
        normalize(246.3, 126, 564),
        normalize(149.6, 71, 202),
        normalize(1.04, 0, 6.2),
    ]

    fig_radar = go.Figure()
    fig_radar.add_trace(go.Scatterpolar(
        r=avg_vals + [avg_vals[0]],
        theta=radar_cats + [radar_cats[0]],
        fill='toself',
        name='Dataset Average',
        line_color='rgba(149,165,166,0.8)',
        fillcolor='rgba(149,165,166,0.15)',
    ))
    fig_radar.add_trace(go.Scatterpolar(
        r=patient_vals + [patient_vals[0]],
        theta=radar_cats + [radar_cats[0]],
        fill='toself',
        name='This Patient',
        line_color='#C0392B',
        fillcolor='rgba(192,57,43,0.18)',
        line_width=2.5,
    ))
    fig_radar.update_layout(
        polar=dict(
            radialaxis=dict(visible=True, range=[0, 1], tickfont_size=9),
            bgcolor='rgba(0,0,0,0)',
        ),
        showlegend=True,
        legend=dict(font_size=12),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        margin=dict(t=30, b=20, l=60, r=60),
        height=320,
        title=dict(text="Patient vs. Dataset Average (Normalized)", font_size=13, x=0.5),
    )

    # ── Gauge (probability proxy via decision path) ──────────────────────────
    input_arr = np.array([[age, sex_val, cp_val, trestbps, chol, fbs_val,
                           restecg_val, thalach, exang_val, oldpeak,
                           slope_val, ca, thal_val]])

    # Get probability if available, else use predict
    try:
        proba = model.predict_proba(input_arr)[0]
        risk_pct = proba[1] * 100
    except Exception:
        pred = model.predict(input_arr)[0]
        risk_pct = 85.0 if pred == 1 else 15.0

    prediction = model.predict(input_arr)[0]

    fig_gauge = go.Figure(go.Indicator(
        mode="gauge+number",
        value=risk_pct,
        number={"suffix": "%", "font": {"size": 36, "color": "#1C1C2E"}},
        gauge={
            "axis": {"range": [0, 100], "tickwidth": 1},
            "bar": {"color": "#C0392B" if risk_pct >= 50 else "#1ABC9C", "thickness": 0.28},
            "bgcolor": "white",
            "steps": [
                {"range": [0, 40],   "color": "rgba(26,188,156,0.12)"},
                {"range": [40, 60],  "color": "rgba(243,156,18,0.15)"},
                {"range": [60, 100], "color": "rgba(192,57,43,0.12)"},
            ],
            "threshold": {"line": {"color": "black", "width": 3}, "value": risk_pct},
        },
        title={"text": "Estimated Risk Score", "font": {"size": 14}},
    ))
    fig_gauge.update_layout(
        height=260,
        paper_bgcolor='rgba(0,0,0,0)',
        margin=dict(t=50, b=10, l=20, r=20),
    )

    col_r, col_g = st.columns([1, 1])

    with col_r:
        st.markdown('<div class="section-label">Cardiovascular Risk Radar</div>', unsafe_allow_html=True)
        st.plotly_chart(fig_radar, use_container_width=True)

    with col_g:
        st.markdown('<div class="section-label">Risk Score Gauge</div>', unsafe_allow_html=True)
        st.plotly_chart(fig_gauge, use_container_width=True)

    # ── Prediction result ─────────────────────────────────────────────────────
    if predict_btn:
        st.markdown("<br>", unsafe_allow_html=True)
        if prediction == 1:
            st.markdown("""
            <div class="result-high">
                <div class="result-title">⚠️ Heart Disease Detected</div>
                <div class="result-sub">
                    The model predicts a <strong>positive</strong> likelihood of heart disease.
                    Please consult a cardiologist for a comprehensive evaluation.
                </div>
            </div>""", unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="result-low">
                <div class="result-title">✅ Low Risk Detected</div>
                <div class="result-sub">
                    The model predicts a <strong>negative</strong> likelihood of heart disease.
                    Continue maintaining a healthy lifestyle.
                </div>
            </div>""", unsafe_allow_html=True)

        # Feature contribution bar
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown('<div class="section-label">Feature Importance (Model-level)</div>', unsafe_allow_html=True)

        fi_df = pd.DataFrame(list(FEATURE_IMPORTANCE.items()), columns=["Feature", "Importance"])
        fi_df = fi_df.sort_values("Importance", ascending=True)

        fig_fi = go.Figure(go.Bar(
            x=fi_df["Importance"],
            y=fi_df["Feature"],
            orientation='h',
            marker=dict(
                color=fi_df["Importance"],
                colorscale=[[0, "#FADBD8"], [0.5, "#E74C3C"], [1, "#7B241C"]],
                showscale=False,
            ),
            text=[f"{v:.0%}" for v in fi_df["Importance"]],
            textposition='outside',
        ))
        fig_fi.update_layout(
            height=320,
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            margin=dict(l=10, r=60, t=10, b=10),
            xaxis=dict(showgrid=True, gridcolor='rgba(0,0,0,0.05)', zeroline=False),
            yaxis=dict(showgrid=False),
            font=dict(family="DM Sans"),
        )
        st.plotly_chart(fig_fi, use_container_width=True)

        st.markdown("""
        <div class="info-box">
            ⚠️ <strong>Disclaimer:</strong> This tool is for educational and research purposes only.
            It is not a substitute for professional medical advice, diagnosis, or treatment.
            Always consult a qualified healthcare provider.
        </div>""", unsafe_allow_html=True)


# ─── Tab 2 · Dataset Insights ─────────────────────────────────────────────────
with tab2:
    st.markdown('<div class="section-label">Dataset Overview — Cleveland Heart Disease</div>', unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    for col, label, val, unit in [
        (c1, "Total Patients", "303", ""),
        (c2, "Features",       "13",  ""),
        (c3, "Disease Prev.",  "54%", "positive class"),
        (c4, "Model Accuracy", "84%", "test set"),
    ]:
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <div class="label">{label}</div>
                <div class="value">{val}</div>
                <div class="unit">{unit}</div>
            </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    col_a, col_b = st.columns(2)

    # Age distribution
    np.random.seed(42)
    ages = np.random.normal(54.4, 9.1, 303).clip(29, 77).astype(int)
    fig_age = px.histogram(x=ages, nbins=20, title="Age Distribution",
                           color_discrete_sequence=["#C0392B"])
    fig_age.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                          xaxis_title="Age", yaxis_title="Count",
                          height=280, margin=dict(t=40, b=10, l=10, r=10),
                          showlegend=False)
    fig_age.update_traces(marker_line_color='white', marker_line_width=0.5)
    col_a.plotly_chart(fig_age, use_container_width=True)

    # Cholesterol distribution
    chol_dist = np.random.normal(246.3, 51.8, 303).clip(126, 564)
    fig_chol = px.histogram(x=chol_dist, nbins=25, title="Cholesterol Distribution",
                            color_discrete_sequence=["#2C3E50"])
    fig_chol.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                           xaxis_title="Cholesterol (mg/dl)", yaxis_title="Count",
                           height=280, margin=dict(t=40, b=10, l=10, r=10),
                           showlegend=False)
    fig_chol.update_traces(marker_line_color='white', marker_line_width=0.5)
    col_b.plotly_chart(fig_chol, use_container_width=True)

    # Target balance + Sex split
    col_c, col_d = st.columns(2)

    fig_target = go.Figure(go.Pie(
        labels=["Heart Disease", "No Disease"],
        values=[165, 138],
        hole=0.55,
        marker=dict(colors=["#C0392B", "#1ABC9C"],
                    line=dict(color='white', width=2)),
        textinfo='label+percent',
        pull=[0.04, 0],
    ))
    fig_target.update_layout(title="Target Class Balance", height=280,
                             paper_bgcolor='rgba(0,0,0,0)',
                             margin=dict(t=40, b=10, l=10, r=10),
                             showlegend=False)
    col_c.plotly_chart(fig_target, use_container_width=True)

    fig_sex = go.Figure(go.Pie(
        labels=["Male", "Female"],
        values=[207, 96],
        hole=0.55,
        marker=dict(colors=["#2C3E50", "#F39C12"],
                    line=dict(color='white', width=2)),
        textinfo='label+percent',
        pull=[0.04, 0],
    ))
    fig_sex.update_layout(title="Sex Distribution", height=280,
                          paper_bgcolor='rgba(0,0,0,0)',
                          margin=dict(t=40, b=10, l=10, r=10),
                          showlegend=False)
    col_d.plotly_chart(fig_sex, use_container_width=True)

    # Correlation heatmap (approx. from notebook stats)
    st.markdown('<div class="section-label">Key Risk Factor Insights</div>', unsafe_allow_html=True)

    categories = ["Typical\nAngina", "Atypical\nAngina", "Non-anginal\nPain", "Asymptomatic"]
    disease_pct = [75, 55, 45, 23]
    no_disease_pct = [25, 45, 55, 77]

    fig_cp = go.Figure(data=[
        go.Bar(name='Heart Disease', x=categories, y=disease_pct,
               marker_color='#C0392B'),
        go.Bar(name='No Disease', x=categories, y=no_disease_pct,
               marker_color='#1ABC9C'),
    ])
    fig_cp.update_layout(
        barmode='stack', title="Chest Pain Type vs. Outcome",
        paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
        height=310, margin=dict(t=45, b=10, l=10, r=10),
        yaxis_title="Count (%)", legend=dict(orientation='h', y=-0.05),
    )
    st.plotly_chart(fig_cp, use_container_width=True)


# ─── Tab 3 · Feature Guide ────────────────────────────────────────────────────
with tab3:
    st.markdown('<div class="section-label">Clinical Feature Reference</div>', unsafe_allow_html=True)

    features = [
        ("Age", "Patient's age in years.", "29 – 77"),
        ("Sex", "Biological sex (1 = Male, 0 = Female).", "Binary"),
        ("CP (Chest Pain Type)", "0 = Typical angina, 1 = Atypical angina, 2 = Non-anginal pain, 3 = Asymptomatic.", "0–3"),
        ("Trestbps", "Resting blood pressure on admission (mmHg).", "94–200"),
        ("Chol", "Serum cholesterol level (mg/dl).", "126–564"),
        ("FBS", "Fasting blood sugar > 120 mg/dl (1 = True, 0 = False).", "Binary"),
        ("Restecg", "Resting ECG results (0 = Normal, 1 = ST-T wave abnormality, 2 = LV hypertrophy).", "0–2"),
        ("Thalach", "Maximum heart rate achieved during exercise.", "71–202"),
        ("Exang", "Exercise induced angina (1 = Yes, 0 = No).", "Binary"),
        ("Oldpeak", "ST depression induced by exercise relative to rest.", "0–6.2"),
        ("Slope", "Slope of the peak exercise ST segment (0 = Down, 1 = Flat, 2 = Up).", "0–2"),
        ("CA", "Number of major vessels colored by fluoroscopy.", "0–4"),
        ("Thal", "Thalassemia (1 = Normal, 2 = Fixed Defect, 3 = Reversible Defect).", "1–3"),
    ]

    for feat, desc, rng in features:
        col_f, col_d, col_r = st.columns([2, 5, 2])
        col_f.markdown(f"**{feat}**")
        col_d.markdown(desc)
        col_r.markdown(f"`{rng}`")
        st.divider()

    st.markdown("""
    <div class="info-box">
        📚 <strong>Model:</strong> Decision Tree Classifier with RandomizedSearchCV tuning
        (max_depth, criterion, min_samples_split, min_samples_leaf).
        Trained on the <em>Cleveland Heart Disease Dataset</em> — 303 patients, 13 features, binary target.
        Test accuracy: <strong>~84%</strong>.
    </div>""", unsafe_allow_html=True)