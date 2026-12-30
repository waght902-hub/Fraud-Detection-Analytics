import os
import joblib
import pandas as pd
import plotly.express as px
import streamlit as st

# ============================================================================
# PAGE CONFIGURATION & CUSTOM STYLING
# ============================================================================
st.set_page_config(
    page_title="FraudGuard Analytics",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #081225, #101D36, #142544);
    color: #FFFFFF;
}
header[data-testid="stHeader"] {
    background: transparent;
}
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101B32, #172747);
    border-right: 1px solid #30466B;
}
[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}
h1, h2, h3 {
    color: #FFFFFF !important;
}
p, label {
    color: #E2E8F0;
}
[data-testid="stMetric"] {
    background: linear-gradient(145deg, #1B3155, #142542);
    border: 1px solid #365783;
    border-radius: 16px;
    padding: 20px;
    box-shadow: 0 8px 22px rgba(0,0,0,0.25);
}
[data-testid="stMetricLabel"] {
    color: #CBD5E1 !important;
}
[data-testid="stMetricValue"] {
    color: #60D5FF !important;
    font-weight: 800;
}
.hero {
    background: linear-gradient(110deg, #1746A2, #5636C9, #087F8C);
    padding: 30px;
    border-radius: 20px;
    border: 1px solid #668BFF;
    margin-bottom: 22px;
}
.hero h1, .hero p {
    color: white !important;
}
div.stButton > button,
div.stDownloadButton > button,
div.stFormSubmitButton > button {
    background: linear-gradient(90deg, #2563EB, #6D45D9);
    color: white !important;
    border: none;
    border-radius: 10px;
    font-weight: 700;
}
div.stButton > button:hover {
    background: linear-gradient(90deg, #1D4ED8, #7C3AED);
    border: 1px solid #93C5FD;
}
.status-box {
    background: #123D36;
    border: 1px solid #16866B;
    padding: 14px;
    border-radius: 12px;
    color: #6EE7B7 !important;
    font-weight: bold;
    margin-bottom: 18px;
}
hr {
    border-color: #365783;
}
[data-testid="stDataFrame"] {
    border: 1px solid #365783;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

# ============================================================================
# AUTHENTICATION
# ============================================================================
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if not st.session_state.authenticated:
    st.markdown("""
    <div class="hero">
        <h1>🛡️ FraudGuard Admin Login</h1>
        <p>Secure Access to Enterprise Financial Risk & Anomaly Intelligence Platform</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 1.4, 1])
    with col2:
        st.markdown("## 🔐 Admin Authentication")
        with st.form("admin_login"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            login = st.form_submit_button("Login to Dashboard", use_container_width=True)

        if login:
            try:
                valid_user = st.secrets["ADMIN_USER"]
                valid_pass = st.secrets["ADMIN_PASS"]
            except Exception:
                valid_user = "tejas"
                valid_pass = "tejas@123"

            if username == valid_user and password == valid_pass:
                st.session_state.authenticated = True
                st.rerun()
            else:
                st.error("Invalid Username or Password")
    st.stop()

# ============================================================================
# SMART FILE & MODEL LOADERS
# ============================================================================
def resolve_path(candidates):
    for p in candidates:
        if os.path.exists(p):
            return p
    return None

@st.cache_data
def load_master_data():
    master_path = resolve_path([
        "master_fraud_analytics.csv",
        "Fraud_Detection_Analytics_Dataset_100K/dataset/master_fraud_analytics.csv"
    ])
    if master_path:
        df = pd.read_csv(master_path)
    else:
        tx_path = resolve_path([
            "transactions.csv",
            "Fraud_Detection_Analytics_Dataset_100K/dataset/transactions.csv"
        ])
        if not tx_path:
            raise FileNotFoundError("Neither 'master_fraud_analytics.csv' nor 'transactions.csv' was found.")
        df = pd.read_csv(tx_path)

    if "timestamp" in df.columns:
        df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
        if "hour" not in df.columns:
            df["hour"] = df["timestamp"].dt.hour
    return df

@st.cache_resource
def load_ml_artifacts():
    model_path = resolve_path([
        "models/fraud_detection_model.pkl",
        "fraud_detection_model.pkl",
        "models/fraud_detection_model_standard.pkl",
        "fraud_detection_model_standard.pkl"
    ])
    scaler_path = resolve_path([
        "models/fraud_scaler.pkl",
        "fraud_scaler.pkl",
        "models/fraud_scaler_standard.pkl",
        "fraud_scaler_standard.pkl"
    ])
    if not model_path or not scaler_path:
        return None, None
    return joblib.load(model_path), joblib.load(scaler_path)

try:
    df = load_master_data()
    rf_model, scaler = load_ml_artifacts()
except Exception as e:
    st.error(f"Startup Error: {e}")
    st.stop()

# Core Metrics
fraud_df = df[df["is_suspicious"] == 1]
normal_df = df[df["is_suspicious"] == 0]
total_tx = len(df)
total_fraud = len(fraud_df)
fraud_rate = (total_fraud / total_tx) * 100 if total_tx > 0 else 0
total_exposure = fraud_df["amount"].sum()

# ============================================================================
# SIDEBAR NAVIGATION
# ============================================================================
st.sidebar.markdown("""
# 🛡️ FraudGuard
ENTERPRISE RISK INTELLIGENCE
""")
st.sidebar.markdown("---")

selected_page = st.sidebar.radio(
    "MAIN NAVIGATION",
    [
        "Dashboard Overview",
        "Fraud & Merchant Analytics",
        "Anomaly & Risk Intelligence",
        "Transaction Explorer",
        "AI Fraud Prediction (Single & Batch)"
    ]
)

st.sidebar.markdown("---")
st.sidebar.markdown("""
### 🟢 SYSTEM STATUS
- **Dataset:** 100K Master Records
- **ML Pipeline:** Multi-Feature Active
- **SQL Audit:** Synced
""")
st.sidebar.markdown("---")
st.sidebar.caption("FraudGuard Analytics v3.0 Enterprise")

if st.sidebar.button("🚪 Logout", use_container_width=True):
    st.session_state.authenticated = False
    st.rerun()

# ============================================================================
# PAGE 1: DASHBOARD OVERVIEW
# ============================================================================
if selected_page == "Dashboard Overview":
    st.markdown("""
    <div class="hero">
        <h1>🛡️ FraudGuard Executive Overview</h1>
        <p>Real-time financial transaction monitoring, exposure tracking, and hourly risk trends.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        f'<div class="status-box">● Master Analytics Dataset Active ({total_tx:,} Transactions) | Total Fraud Exposure: ₹{total_exposure:,.2f}</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Transactions", f"{total_tx:,}")
    col2.metric("Suspicious Transactions", f"{total_fraud:,}")
    col3.metric("Fraud Rate %", f"{fraud_rate:.2f}%")
    col4.metric("Fraud Exposure (INR)", f"₹{total_exposure/1e7:.2f} Cr" if total_exposure >= 1e7 else f"₹{total_exposure:,.0f}")

    st.markdown("---")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### ⏰ Hourly Fraud Activity Trend")
        if "hour" in df.columns:
            hourly = df.groupby("hour")["is_suspicious"].sum().reset_index()
            hourly.columns = ["Hour of Day", "Suspicious Count"]
            fig_hour = px.area(
                hourly,
                x="Hour of Day",
                y="Suspicious Count",
                markers=True,
                template="plotly_dark",
                color_discrete_sequence=["#F43F5E"]
            )
            fig_hour.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font_color="white")
            st.plotly_chart(fig_hour, use_container_width=True)

    with col2:
        st.markdown("### 💳 Fraud Exposure by Channel (INR)")
        ch_exp = fraud_df.groupby("channel")["amount"].sum().reset_index().sort_values(by="amount", ascending=False)
        ch_exp.columns = ["Channel", "Exposure (INR)"]
        fig_ch = px.bar(
            ch_exp,
            x="Channel",
            y="Exposure (INR)",
            color="Channel",
            text_auto=".2s",
            template="plotly_dark",
            color_discrete_sequence=["#38BDF8", "#8B5CF6", "#14B8A6", "#F59E0B", "#F43F5E"]
        )
        fig_ch.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font_color="white", showlegend=False)
        st.plotly_chart(fig_ch, use_container_width=True)

    st.markdown("---")
    st.markdown("### 🕒 Latest Suspicious Transactions")
    display_cols = [c for c in ["transaction_id", "account_id", "timestamp", "amount", "channel", "merchant_category", "risk_category", "suspicion_reason"] if c in df.columns]
    st.dataframe(fraud_df[display_cols].tail(10), use_container_width=True, hide_index=True)

    col1, col2 = st.columns(2)
    col1.download_button("📥 Download Master Analytics CSV", df.to_csv(index=False).encode("utf-8"), "master_fraud_analytics.csv", "text/csv", use_container_width=True)
    col2.download_button("📥 Download Suspicious Transactions CSV", fraud_df.to_csv(index=False).encode("utf-8"), "suspicious_transactions.csv", "text/csv", use_container_width=True)

# ============================================================================
# PAGE 2: FRAUD & MERCHANT ANALYTICS
# ============================================================================
elif selected_page == "Fraud & Merchant Analytics":
    st.markdown("""
    <div class="hero">
        <h1>📊 Fraud, Merchant & Investigation Audit</h1>
        <p>Deep-dive into merchant category risk, regional exposure, and human investigation outcomes.</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### 🚨 Fraud Detection Reasons")
        reasons = fraud_df["suspicion_reason"].value_counts().reset_index()
        reasons.columns = ["Reason", "Count"]
        fig_r = px.bar(reasons, x="Reason", y="Count", color="Reason", text="Count", template="plotly_dark", color_discrete_sequence=["#F43F5E", "#F59E0B", "#8B5CF6"])
        fig_r.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font_color="white", showlegend=False)
        st.plotly_chart(fig_r, use_container_width=True)

    with col2:
        st.markdown("### 🏪 Fraud Count by Merchant Category")
        if "merchant_category" in fraud_df.columns:
            merch = fraud_df["merchant_category"].value_counts().reset_index()
            merch.columns = ["Merchant Category", "Fraud Count"]
            fig_m = px.bar(merch, x="Fraud Count", y="Merchant Category", orientation="h", color="Merchant Category", text="Fraud Count", template="plotly_dark")
            fig_m.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font_color="white", showlegend=False)
            st.plotly_chart(fig_m, use_container_width=True)

    st.markdown("---")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### 🌍 Regional Fraud Exposure (INR)")
        reg_col = "region_acc" if "region_acc" in fraud_df.columns else ("region" if "region" in fraud_df.columns else None)
        if reg_col:
            reg = fraud_df.groupby(reg_col)["amount"].sum().reset_index().sort_values(by="amount", ascending=False)
            reg.columns = ["Region", "Exposure (INR)"]
            fig_reg = px.bar(reg, x="Region", y="Exposure (INR)", color="Region", text_auto=".2s", template="plotly_dark")
            fig_reg.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font_color="white", showlegend=False)
            st.plotly_chart(fig_reg, use_container_width=True)

    with col2:
        st.markdown("### 🔍 Investigation Review Outcomes")
        if "review_outcome" in df.columns:
            reviewed = df[df["review_outcome"] != "Not Reviewed"]["review_outcome"].value_counts().reset_index()
            reviewed.columns = ["Outcome", "Cases"]
            fig_inv = px.pie(reviewed, names="Outcome", values="Cases", hole=0.5, template="plotly_dark", color_discrete_sequence=["#F43F5E", "#10B981", "#F59E0B", "#38BDF8"])
            fig_inv.update_layout(paper_bgcolor="rgba(0,0,0,0)", font_color="white")
            st.plotly_chart(fig_inv, use_container_width=True)

# ============================================================================
# PAGE 3: ANOMALY & RISK INTELLIGENCE
# ============================================================================
elif selected_page == "Anomaly & Risk Intelligence":
    st.markdown("""
    <div class="hero">
        <h1>🔬 Multi-Feature Anomaly & Behavioral Intelligence</h1>
        <p>Isolation Forest behavioral scoring across Amount, Hour, Account Velocity, and Spend Spike Ratio.</p>
    </div>
    """, unsafe_allow_html=True)

    if "risk_category" not in df.columns:
        st.warning("Run Step 1 pipeline first to generate multi-feature anomaly columns.")
        st.stop()

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("High Risk Anomalies", f"{(df['risk_category'] == 'High Risk').sum():,}")
    col2.metric("Medium Risk Anomalies", f"{(df['risk_category'] == 'Medium Risk').sum():,}")
    col3.metric("Low Risk Anomalies", f"{(df['risk_category'] == 'Low Risk').sum():,}")
    avg_ratio = df.loc[df["risk_category"] == "High Risk", "amount_to_avg_ratio"].mean() if "amount_to_avg_ratio" in df.columns else 0
    col4.metric("High-Risk Spend Multiplier", f"{avg_ratio:.1f}x")

    st.markdown("---")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### 🎯 Risk Category Distribution")
        rc = df[df["risk_category"] != "Normal"]["risk_category"].value_counts().reset_index()
        rc.columns = ["Risk Category", "Count"]
        fig_rc = px.bar(
            rc, x="Risk Category", y="Count", color="Risk Category", text="Count", template="plotly_dark",
            color_discrete_map={"High Risk": "#F43F5E", "Medium Risk": "#F59E0B", "Low Risk": "#38BDF8"}
        )
        fig_rc.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font_color="white", showlegend=False)
        st.plotly_chart(fig_rc, use_container_width=True)

    with col2:
        st.markdown("### ⚡ Top 10 High-Velocity Accounts")
        top_acc = df.groupby("account_id").agg(tx_count=("transaction_id", "count"), total_amt=("amount", "sum")).reset_index()
        top_acc = top_acc.sort_values(by="tx_count", ascending=False).head(10)
        fig_acc = px.bar(top_acc, x="account_id", y="tx_count", text="tx_count", template="plotly_dark", color_discrete_sequence=["#8B5CF6"])
        fig_acc.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font_color="white", xaxis_title="Account ID", yaxis_title="Transactions")
        st.plotly_chart(fig_acc, use_container_width=True)

    st.markdown("---")
    st.markdown("### 🚨 Priority Investigation Queue")
    risk_choice = st.selectbox("Select Risk Tier", ["High Risk", "Medium Risk", "Low Risk"])
    q_df = df[df["risk_category"] == risk_choice].sort_values(by="anomaly_score")
    q_cols = [c for c in ["transaction_id", "account_id", "amount", "amount_to_avg_ratio", "acc_tx_count", "channel", "anomaly_score", "risk_category", "review_outcome"] if c in q_df.columns]
    st.dataframe(q_df[q_cols].head(100), use_container_width=True, hide_index=True)

    st.download_button(
        f"📥 Download {risk_choice} Queue CSV",
        q_df[q_cols].to_csv(index=False).encode("utf-8"),
        f"{risk_choice.lower().replace(' ', '_')}_queue.csv",
        "text/csv"
    )

# ============================================================================
# PAGE 4: TRANSACTION EXPLORER
# ============================================================================
elif selected_page == "Transaction Explorer":
    st.markdown("""
    <div class="hero">
        <h1>📂 Enterprise Transaction Explorer</h1>
        <p>Multi-dimensional filtering across Fraud Status, Payment Channel, and Risk Tier.</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        status_f = st.selectbox("Fraud Status", ["All", "Fraud Only", "Normal Only"])
    with col2:
        channel_f = st.selectbox("Payment Channel", ["All"] + sorted(df["channel"].dropna().unique().tolist()))
    with col3:
        risk_options = ["All"] + sorted(df["risk_category"].dropna().unique().tolist()) if "risk_category" in df.columns else ["All"]
        risk_f = st.selectbox("Anomaly Risk Tier", risk_options)

    filtered = df.copy()
    if status_f == "Fraud Only":
        filtered = filtered[filtered["is_suspicious"] == 1]
    elif status_f == "Normal Only":
        filtered = filtered[filtered["is_suspicious"] == 0]

    if channel_f != "All":
        filtered = filtered[filtered["channel"] == channel_f]
    if risk_f != "All" and "risk_category" in filtered.columns:
        filtered = filtered[filtered["risk_category"] == risk_f]

    c1, c2, c3 = st.columns(3)
    c1.metric("Filtered Records", f"{len(filtered):,}")
    c2.metric("Fraud Count", f"{(filtered['is_suspicious'] == 1).sum():,}")
    c3.metric("Total Value (INR)", f"₹{filtered['amount'].sum():,.2f}")

    st.dataframe(filtered.head(500), use_container_width=True, hide_index=True)
    st.download_button("📥 Download Filtered Data (CSV)", filtered.to_csv(index=False).encode("utf-8"), "filtered_transactions.csv", "text/csv")

# ============================================================================
# PAGE 5: AI FRAUD PREDICTION (SINGLE & BATCH CSV UPLOAD)
# ============================================================================
elif selected_page == "AI Fraud Prediction (Single & Batch)":
    st.markdown("""
    <div class="hero">
        <h1>🤖 AI Fraud Prediction Center</h1>
        <p>Score individual transactions in real-time or upload a batch CSV file for automated risk scoring.</p>
    </div>
    """, unsafe_allow_html=True)

    if rf_model is None or scaler is None:
        st.error("Trained model files (.pkl) were not found in root or 'models/' directory.")
        st.stop()

    feature_columns = [
        "amount", "hour", "day", "month", "day_of_week",
        "channel_ATM", "channel_Card", "channel_NetBanking", "channel_UPI", "channel_Wallet",
        "transaction_type_Deposit", "transaction_type_Payment", "transaction_type_Transfer", "transaction_type_Withdrawal",
        "status_Failed", "status_Pending", "status_Success"
    ]
    numeric_columns = ["amount", "hour", "day", "month", "day_of_week"]

    tab1, tab2 = st.tabs(["🔍 Single Transaction Scoring", "📤 Batch CSV Upload & Scoring"])

    with tab1:
        with st.form("single_tx_form"):
            col1, col2 = st.columns(2)
            with col1:
                amount = st.number_input("Transaction Amount (₹)", min_value=1.0, value=12500.0, step=500.0)
                channel = st.selectbox("Channel", ["UPI", "Card", "ATM", "NetBanking", "Wallet"])
                tx_type = st.selectbox("Transaction Type", ["Deposit", "Payment", "Transfer", "Withdrawal"])
                status = st.selectbox("Status", ["Success", "Failed", "Pending"])
            with col2:
                hour = st.slider("Hour (0-23)", 0, 23, 2)
                day = st.slider("Day (1-31)", 1, 31, 15)
                month = st.slider("Month (1-12)", 1, 12, 11)
                day_of_week = st.selectbox("Day of Week (0=Mon, 6=Sun)", list(range(7)))

            submit_single = st.form_submit_button("🚀 Analyze Transaction Risk", use_container_width=True)

        if submit_single:
            inp = pd.DataFrame(0, index=[0], columns=feature_columns)
            inp["amount"] = amount
            inp["hour"] = hour
            inp["day"] = day
            inp["month"] = month
            inp["day_of_week"] = day_of_week
            inp[f"channel_{channel}"] = 1
            inp[f"transaction_type_{tx_type}"] = 1
            inp[f"status_{status}"] = 1
            inp[numeric_columns] = scaler.transform(inp[numeric_columns])

            pred = rf_model.predict(inp)[0]
            prob = rf_model.predict_proba(inp)[0][1] * 100

            col1, col2 = st.columns(2)
            col1.metric("Fraud Probability", f"{prob:.2f}%")
            col2.metric("Transaction Amount", f"₹{amount:,.2f}")

            if pred == 1:
                st.error("🚨 HIGH RISK: FRAUDULENT TRANSACTION DETECTED")
            else:
                st.success("✅ LOW RISK: LEGITIMATE TRANSACTION")
            st.progress(min(int(prob), 100))

    with tab2:
        st.markdown("### Upload Transaction CSV for Bulk AI Scoring")
        st.info("Required columns in CSV: `amount`, `channel`, `transaction_type`, `status`, and either `timestamp` or (`hour`, `day`, `month`, `day_of_week`).")
        uploaded_file = st.file_uploader("Choose a CSV file", type=["csv"])

        if uploaded_file is not None:
            batch_df = pd.read_csv(uploaded_file)
            st.write(f"Loaded **{len(batch_df):,}** rows. Preview:")
            st.dataframe(batch_df.head(5), use_container_width=True, hide_index=True)

            if st.button("⚡ Run Batch Fraud Prediction", use_container_width=True):
                try:
                    proc = batch_df.copy()
                    if "timestamp" in proc.columns:
                        ts = pd.to_datetime(proc["timestamp"])
                        proc["hour"] = ts.dt.hour
                        proc["day"] = ts.dt.day
                        proc["month"] = ts.dt.month
                        proc["day_of_week"] = ts.dt.dayofweek

                    X_batch = pd.DataFrame(0, index=proc.index, columns=feature_columns)
                    for col in numeric_columns:
                        X_batch[col] = proc[col]

                    for idx, row in proc.iterrows():
                        ch_col = f"channel_{row['channel']}"
                        tt_col = f"transaction_type_{row['transaction_type']}"
                        st_col = f"status_{row['status']}"
                        if ch_col in X_batch.columns:
                            X_batch.at[idx, ch_col] = 1
                        if tt_col in X_batch.columns:
                            X_batch.at[idx, tt_col] = 1
                        if st_col in X_batch.columns:
                            X_batch.at[idx, st_col] = 1

                    X_batch[numeric_columns] = scaler.transform(X_batch[numeric_columns])
                    batch_df["predicted_fraud"] = rf_model.predict(X_batch)
                    batch_df["fraud_probability_pct"] = (rf_model.predict_proba(X_batch)[:, 1] * 100).round(2)

                    flagged_cnt = int(batch_df["predicted_fraud"].sum())
                    st.success(f"✅ Batch Scoring Complete! Flagged **{flagged_cnt:,}** suspicious transactions out of **{len(batch_df):,}**.")
                    st.dataframe(batch_df.head(20), use_container_width=True, hide_index=True)

                    st.download_button(
                        "📥 Download Scored Predictions CSV",
                        batch_df.to_csv(index=False).encode("utf-8"),
                        "batch_fraud_predictions.csv",
                        "text/csv",
                        use_container_width=True
                    )
                except Exception as err:
                    st.error(f"Batch processing failed: {err}")

st.markdown("---")
st.markdown("""
<div style="text-align:center; padding:15px;">
    <h3 style="color:#60A5FA;">🛡️ FraudGuard Analytics v3.0</h3>
    <p style="font-size:13px;">End-to-End Financial Risk Platform | Python • SQL • Machine Learning • Power BI • Streamlit</p>
</div>
""", unsafe_allow_html=True)