import streamlit as st
import pandas as pd
import pickle

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Delivery Time Prediction",
    page_icon="🚚",
    layout="wide"
)

# ---------------- LOAD MODEL ----------------
model = pickle.load(open("model.pkl", "rb"))
ct = pickle.load(open("ct.pkl", "rb"))

# ---------------- CSS ----------------
st.markdown("""
<style>

/* Background */
.stApp{
    background: linear-gradient(135deg,#0F2027,#203A43,#2C5364);
}

/* Title */
.title{
    text-align:center;
    color:white;
    font-size:48px;
    font-weight:bold;
}

.subtitle{
    text-align:center;
    color:#EAEAEA;
    font-size:20px;
    margin-bottom:30px;
}

/* Labels */
[data-testid="stWidgetLabel"] p{
    color:white !important;
    font-size:18px !important;
    font-weight:600 !important;
}

/* Button */
.stButton>button{
    width:100%;
    height:50px;
    border:none;
    border-radius:10px;
    background:linear-gradient(to right,#0072ff,#00c6ff);
    color:white;
    font-size:18px;
    font-weight:bold;
}

.stButton>button:hover{
    background:linear-gradient(to right,#005bea,#00c6ff);
}

/* Metric */
[data-testid="stMetric"]{
    background:white;
    padding:20px;
    border-radius:15px;
}

[data-testid="stMetricLabel"]{
    color:black !important;
}

[data-testid="stMetricValue"]{
    color:#0072ff !important;
    font-size:30px !important;
    font-weight:bold;
}

/* Delivery Tips Card */
.tip-card{
    background:#1E293B;
    padding:25px;
    border-radius:15px;
    box-shadow:0px 5px 20px rgba(0,0,0,0.4);
}

.tip-title{
    color:#00C6FF;
    font-size:28px;
    font-weight:bold;
    margin-bottom:15px;
}

.tip-card ul{
    padding-left:20px;
}

.tip-card li{
    color:white;
    font-size:18px;
    margin-bottom:12px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown(
    "<div class='title'>Delivery Time Prediction System 🚚</div>",
    unsafe_allow_html=True
)


# ---------------- LAYOUT ----------------
left, right = st.columns([2,1])

with left:

    distance = st.number_input(
        "Distance (km) 📍",
        min_value=0.0,
        value=10.0,
        step=1.0
    )

    weather = st.selectbox(
        "Weather 🌦",
        ["Clear","Foggy","Rainy","Snowy","Windy"]
    )

    traffic = st.selectbox(
        "Traffic Level 🚦",
        ["Low","Medium","High"]
    )

    time = st.selectbox(
        "Time of Day 🕒",
        ["Morning","Afternoon","Evening","Night"]
    )

    vehicle = st.selectbox(
        "Vehicle Type 🛵",
        ["Bike","Scooter","Car"]
    )

    prep = st.slider(
        "Preparation Time (Minutes)🍔",
        0,
        60,
        15
    )

    experience = st.slider(
        "Courier Experience (Years) 👨‍💼",
        0.0,
        20.0,
        3.0,
        0.5
    )

    predict = st.button("Predict Delivery Time 🚀")

with right:

    

    st.container(border=True)

    st.markdown("""
    <div style="
    background-color:#1E293B;
    padding:20px;
    border-radius:15px;
    ">

    <h2 style="color:white;">Delivery Tips</h2>

    <p style="color:white; font-size:18px;">
    For Faster Delivery
    </p>

    <ul style="color:white; font-size:18px; line-height:2;">
    <li>✔ Less Traffic</li>
    <li>✔ Clear Weather</li>
    <li>✔ Short Distance</li>
    <li>✔ Experienced Courier</li>
    </ul>

    </div>
    """, unsafe_allow_html=True)

# ---------------- PREDICTION ----------------

if predict:

    user_data = pd.DataFrame([[
        distance,
        weather,
        traffic,
        time,
        vehicle,
        prep,
        experience
    ]], columns=[
        "Distance_km",
        "Weather",
        "Traffic_Level",
        "Time_of_Day",
        "Vehicle_Type",
        "Preparation_Time_min",
        "Courier_Experience_yrs"
    ])

    transformed = ct.transform(user_data)

    prediction = model.predict(transformed)[0]

    st.markdown("---")

    st.metric(
        label="Estimated Delivery Time 🚚",
        value=f"{prediction:.2f} Minutes"
    )

    if prediction <= 20:
        st.success("Very Fast Delivery ⚡")

    elif prediction <= 40:
        st.warning("Normal Delivery 🚛")

    else:
        st.error("Delivery May Be Delayed 🐢")