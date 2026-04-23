import streamlit as st
import pandas as pd
import numpy as np
import joblib

import plotly.graph_objects as go

# Load model
model = joblib.load("womens_health_model.pkl")
scaler = joblib.load("scaler.pkl")

st.set_page_config(
    page_title="Women’s Health Risk Assessment",
    layout="centered"
)

st.title("🩺 Women’s Health Risk Assessment System")
st.caption("AI-powered predictive screening tool")

st.divider()

# -------------------------
# USER INPUT FORM
# -------------------------

with st.form("patient_form"):

    st.subheader("👩 Patient Details")

    col1, col2 = st.columns(2)

    with col1:
        age = st.number_input("Age",18,50,24)
        weight = st.number_input("Weight (kg)",40.0,120.0,72.0)
        height = st.number_input("Height (cm)",140.0,190.0,158.0)
        cycle_length = st.number_input("Cycle Length (days)",20,60,40)
        period_duration = st.number_input("Period Duration",2,10,8)

        cycle_regularity = st.selectbox(
            "Cycle Regularity",
            ["Regular","Irregular"]
        )

        acne_severity = st.selectbox(
            "Acne Severity",
            ["None","Mild","Moderate","Severe"]
        )

    with col2:

        hirsutism = st.selectbox(
            "Hair Growth",
            ["No","Yes"]
        )

        hair_fall = st.selectbox(
            "Hair Fall",
            ["No","Yes"]
        )

        fatigue_level = st.selectbox(
            "Fatigue Level",
            ["Low","Medium","High"]
        )

        stress_level = st.selectbox(
            "Stress Level",
            ["Low","Medium","High"]
        )

        exercise_frequency = st.selectbox(
            "Exercise Frequency",
            ["Regularly","Sometimes","Rarely"]
        )

        diet_type = st.selectbox(
            "Diet Type",
            ["Healthy","Balanced","Junk/High Carb"]
        )

        hemoglobin = st.number_input("Hemoglobin",6.0,18.0,9.8)
        tsh_level = st.number_input("TSH Level",0.1,20.0,6.5)
        sleep_hours = st.number_input("Sleep Hours",3,12,5)

    submitted = st.form_submit_button("🔍 Generate Health Report")


# -------------------------
# BMI CALCULATION
# -------------------------

bmi = weight / ((height/100)**2)
st.info(f"📌 Calculated BMI: **{round(bmi,2)}**")


# -------------------------
# PREDICTION
# -------------------------

if submitted:

    input_data = pd.DataFrame([{
        "age": age,
        "weight": weight,
        "height": height,
        "cycle_length": cycle_length,
        "cycle_regularity": cycle_regularity,
        "period_duration": period_duration,
        "acne_severity": acne_severity,
        "hirsutism": hirsutism,
        "hair_fall": hair_fall,
        "fatigue_level": fatigue_level,
        "stress_level": stress_level,
        "exercise_frequency": exercise_frequency,
        "diet_type": diet_type,
        "hemoglobin": hemoglobin,
        "tsh_level": tsh_level,
        "sleep_hours": sleep_hours,
        "bmi": bmi
    }])

    cat_cols = [
        "cycle_regularity","acne_severity","hirsutism","hair_fall",
        "fatigue_level","stress_level","exercise_frequency","diet_type"
    ]
    le = joblib.load("encoder_cycle.pkl")
    for c in cat_cols:
        input_data[c] = le.fit_transform(input_data[c])

    input_scaled = scaler.transform(input_data)

    probs = model.predict_proba(input_scaled)
    print(probs)

    st.divider()
    st.header("🩺 Health Risk Report")
    st.subheader("📊 Risk Probability Display")

    col1, col2, col3 = st.columns(3)

    diseases = ["PCOS", "Thyroid Disorder", "Anemia"]

    def create_donut_chart(value):
        fig = go.Figure(data=[go.Pie(
            values=[value, 100 - value],
            hole=0.75,
            marker_colors=["#4B2E1E", "#EAEAEA"],
            textinfo='none'
        )])

        fig.update_layout(
            showlegend=False,
            margin=dict(t=0, b=0, l=0, r=0),
            annotations=[
                dict(
                    text=f"{int(value)}%",
                    x=0.5, y=0.5,
                    font_size=28,
                    showarrow=False
                )
            ]
        )

        return fig

    for i, (col, d) in enumerate(zip([col1, col2, col3], diseases)):

        prob = probs[i][0][1] * 100

        with col:
            st.plotly_chart(create_donut_chart(prob), width='stretch', key=f"donut_{i}")

            st.markdown(f"<h4 style='text-align:center'>{d}</h4>", unsafe_allow_html=True)

            if prob > 75:
                st.markdown("<p style='text-align:center'><b style='color:red'>High Risk</b></p>", unsafe_allow_html=True)
            elif prob > 50:
                st.markdown("<p style='text-align:center'><b style='color:orange'>Moderate Risk</b></p>", unsafe_allow_html=True)
            else:
                st.markdown("<p style='text-align:center'><b style='color:green'>Low Risk</b></p>", unsafe_allow_html=True)


    st.markdown("<br>", unsafe_allow_html=True)

    diseases = ["PCOS","Thyroid Disorder","Anemia"]
    scores = []

    for i,d in enumerate(diseases):

        prob = probs[i][0][1]*100
        scores.append(prob)

        st.subheader(d)

        st.progress(int(prob))
        st.write(f"**Probability:** {prob:.2f}%")

        if prob > 75:
            st.error("🔴 High Risk")
        elif prob > 50:
            st.warning("🟠 Moderate Risk")
        else:
            st.success("🟢 Low Risk")

        # ---------------- PCOS SUGGESTIONS ----------------

        if d == "PCOS":

            st.markdown("### Key Factors Affecting")

            if cycle_regularity == "Irregular":
                st.write("• Irregular menstrual cycles")

            if bmi > 25:
                st.write("• Higher BMI")

            if acne_severity in ["Moderate","Severe"]:
                st.write("• Acne symptoms")

            if hirsutism == "Yes":
                st.write("• Excess hair growth")

            st.markdown("### Diet Advice")

            if bmi > 25:
                st.write("• Reduce refined carbs and sugary drinks")

            if diet_type == "Junk/High Carb":
                st.write("• Limit processed snacks and fast food")

            st.write("• Add high-fiber foods like oats, vegetables")
            st.write("• Include nuts and seeds")

            st.markdown("### Lifestyle")

            if exercise_frequency == "Rarely":
                st.write("• Start with 30 min brisk walking daily")

            if stress_level == "High":
                st.write("• Practice stress reduction (yoga / meditation)")

            st.write("• Strength training 2-3 times per week")

        # ---------------- THYROID SUGGESTIONS ----------------

        if d == "Thyroid Disorder":

            st.markdown("### Key Factors Affecting")

            if tsh_level > 4:
                st.write("• Higher TSH level")

            if fatigue_level == "High":
                st.write("• High fatigue")

            if hair_fall == "Yes":
                st.write("• Hair fall symptoms")

            st.markdown("### Diet Advice")

            st.write("• Maintain balanced iodine intake")
            st.write("• Include selenium rich foods (eggs, nuts)")
            st.write("• Reduce ultra-processed foods")

            st.markdown("### Lifestyle")

            if sleep_hours < 6:
                st.write("• Improve sleep duration (7–8 hours recommended)")

            st.write("• Moderate regular exercise")

        # ---------------- ANEMIA SUGGESTIONS ----------------

        if d == "Anemia":

            st.markdown("### Key Factors Affecting")

            if hemoglobin < 11:
                st.write("• Low hemoglobin")

            if fatigue_level == "High":
                st.write("• Fatigue symptoms")

            if diet_type == "Junk/High Carb":
                st.write("• Poor diet pattern")

            st.markdown("### Diet Advice")

            st.write("• Include spinach, lentils, dates and pomegranate")
            st.write("• Combine iron foods with vitamin C (orange, lemon)")
            st.write("• Avoid tea/coffee immediately after meals")

            st.markdown("### Lifestyle")

            st.write("• Maintain balanced meals and hydration")

        st.divider()

    # -------------------------
    # OVERALL SCORE
    # -------------------------

    overall = np.mean(scores)

    st.subheader("📊 Overall Health Risk Score")

    st.progress(int(overall))
    st.write(f"Score: **{overall:.1f} / 100**")

    if overall > 70:
        st.error("⚠ Strongly Recommended: Consult a gynecologist.")
    elif overall > 50:
        st.warning("⚠ Medical consultation advised.")
    else:
        st.success("✅ Currently Low Risk")

    st.caption(
        "⚠ This AI tool is not a medical diagnosis. Please consult a healthcare professional."
    )
