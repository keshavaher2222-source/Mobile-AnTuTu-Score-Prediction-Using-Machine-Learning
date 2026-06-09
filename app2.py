import streamlit as st
import joblib
import pandas as pd
import matplotlib.pyplot as plt
import plotly.graph_objects as go
import time

# ---------------- Page Config ----------------
st.set_page_config(
    page_title="AnTuTu Score Predictor",
    page_icon="📱",
    layout="wide"
)

# ---------------- Load Model ----------------
model = joblib.load("antutu_model.pkl")

# ---------------- Title ----------------
st.markdown("<h1 style='text-align: center;'>📱 AnTuTu Score Prediction App</h1>", unsafe_allow_html=True)
st.markdown("---")

# ---------------- Sidebar ----------------
st.sidebar.header("⚙️ Device Specifications")

processor = st.sidebar.selectbox("Processor", [
    'Exynos 2100', 'Apple A16 Bionic', 'Exynos 2200',
       'Apple A15 Bionic', 'Snapdragon 888', 'Snapdragon 8 Gen 2',
       'MediaTek Dimensity 9000', 'MediaTek Dimensity 9200',
       'Snapdragon 8 Gen 1'
])

gpu = st.sidebar.selectbox("GPU", [
    'Adreno 740', 'Xclipse 920', 'Apple GPU 5-core', 'Mali-G715',
       'Mali-G710', 'Apple GPU 6-core', 'Adreno 730'
])

ram = st.sidebar.slider("RAM (GB)", 4, 16, 8)
storage = st.sidebar.selectbox("Storage (GB)", [64, 128, 256, 512])
battery = st.sidebar.slider("Battery (mAh)", 4000, 6000, 5000)
nm = st.sidebar.selectbox("Fabrication (nm)", [4, 5, 6, 7])
launch_year = st.sidebar.selectbox("Launch Year", [2021, 2022, 2023, 2024])
support_5g = st.sidebar.radio("5G Support", ["Yes", "No"])
cpu_cores = st.sidebar.selectbox("CPU Cores", [6, 8])

# ---------------- Layout ----------------
col1, col2 = st.columns(2)

with col1:
    st.subheader("📊 Display Specifications")
    resolution = st.selectbox("Resolution", [
        "2400x1080",
        "3200x1440",
        "2340x1080"
    ])
    width, height = resolution.split("x")
    pixel_count = int(width) * int(height)
    st.metric("Pixel Count", f"{pixel_count:,}")

with col2:
    st.subheader("📋 Device Summary")

    subcol1, subcol2 = st.columns(2)

    # -------- Left Column (5 rows) --------
    with subcol1:
        st.write(f"**🧠 Processor:** {processor}")
        st.write(f"**🎮 GPU:** {gpu}")
        st.write(f"**⚙️ CPU Cores:** {cpu_cores}")
        st.write(f"**💾 RAM:** {ram} GB")
        st.write(f"**📦 Storage:** {storage} GB")

    # -------- Right Column (5 rows) --------
    with subcol2:
        st.write(f"**🔋 Battery:** {battery} mAh")
        st.write(f"**🏭 Fabrication:** {nm} nm")
        st.write(f"**📅 Launch Year:** {launch_year}")
        st.write(f"**📡 5G Support:** {support_5g}")
        st.write(f"**📊 Pixel Count:** {pixel_count:,}")
st.markdown("---")

# ---------------- Prediction ----------------
if st.button("🚀 Predict AnTuTu Score", use_container_width=True):

    input_df = pd.DataFrame({
        'Processor': [processor],
        'CPU_Cores': [cpu_cores],
        'GPU': [gpu],
        'RAM_GB': [ram],
        'Storage_GB': [storage],
        'Battery_mAh': [battery],
        'Fabrication_nm': [nm],
        'Launch_Year': [launch_year],
        '5G_Support': [1 if support_5g == "Yes" else 0],
        'pixel_count': [pixel_count]
    })

    with st.spinner("Analyzing Device Performance..."):
        time.sleep(1)
        prediction = model.predict(input_df)

    score = int(prediction[0])

    st.success(f"🎯 Predicted AnTuTu Score: {score:,}")

    # ---------------- Performance Category ----------------
    if score < 700000:
        level = "Average Performance"
        st.info("🔴 Performance Level: Average Performance")
    elif score < 1000000:
        level = "Good Performance"
        st.warning("🟡 Performance Level: Good Performance")
    else:
        level = "Flagship Performance"
        st.success("🟢 Performance Level: Flagship Performance")

    st.markdown("---")
    st.header("📊 Performance Dashboard")

    # ---------------- 1️⃣ Gauge Chart ----------------
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score,
        title={'text': "AnTuTu Score"},
        gauge={
            'axis': {'range': [0, 1500000]},
            'steps': [
                {'range': [0, 700000], 'color': "red"},
                {'range': [700000, 1000000], 'color': "yellow"},
                {'range': [1000000, 1500000], 'color': "green"}
            ],
        }
    ))
    st.plotly_chart(fig, use_container_width=True)

    # ---------------- 2️⃣ Comparison Bar Chart ----------------
    st.subheader("📈 Score Comparison")

    labels = ["Your Device", "Average Phone", "Flagship Phone"]
    values = [score, 650000, 1200000]

    fig2, ax = plt.subplots()
    ax.bar(labels, values)
    ax.set_ylabel("AnTuTu Score")
    ax.set_title("Device Performance Comparison")
    st.pyplot(fig2)

    # ---------------- 3️⃣ Feature Impact Chart ----------------
    st.subheader("⚙️ Specification Impact (Estimated)")

    features = ["RAM", "Battery", "CPU Cores", "Storage"]
    impact = [ram * 50000, battery / 2, cpu_cores * 70000, storage * 500]

    fig3, ax2 = plt.subplots()
    ax2.bar(features, impact)
    ax2.set_ylabel("Impact Score")
    ax2.set_title("Estimated Feature Contribution")
    st.pyplot(fig3)

    # ---------------- 4️⃣ Pie Chart ----------------
    st.subheader("📉 Market Performance Category")

    sizes = [40, 35, 25]
    labels = ["Average", "Good", "Flagship"]

    fig4, ax3 = plt.subplots()
    ax3.pie(sizes, labels=labels, autopct='%1.1f%%')
    ax3.set_title("Market Distribution")
    st.pyplot(fig4)

    #st.balloons()