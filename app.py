# import streamlit as st
# import pandas as pd
# import numpy as np
# import joblib

# # Load model & scaler
# model = joblib.load("womens_health_model.pkl")
# scaler = joblib.load("scaler.pkl")

# st.set_page_config(page_title="Women’s Health Risk Assessment", layout="wide")

# st.title("🩺 Women’s Health Risk Assessment System")
# st.markdown("AI-powered predictive health screening tool")

# st.divider()

# # -------------------------------
# # 📝 USER INPUT SECTION
# # -------------------------------

# st.header("👩 Patient Details")

# col1, col2 = st.columns(2)

# with col1:
#     age = st.number_input("Age", 18, 50, 24)
#     weight = st.number_input("Weight (kg)", 30.0, 120.0, 72.0)
#     height = st.number_input("Height (cm)", 130.0, 190.0, 158.0)
#     cycle_length = st.number_input("Cycle Length (days)", 20, 60, 40)
#     cycle_regularity = st.selectbox("Cycle Regularity", ["Regular", "Irregular"])
#     period_duration = st.number_input("Period Duration (days)", 2, 15, 8)

# with col2:
#     acne_severity = st.selectbox("Acne Severity", ["None", "Mild", "Moderate", "Severe"])
#     hirsutism = st.selectbox("Hair Growth (Hirsutism)", ["No", "Yes"])
#     hair_fall = st.selectbox("Hair Fall", ["No", "Yes"])
#     fatigue_level = st.selectbox("Fatigue Level", ["Low", "Medium", "High"])
#     stress_level = st.selectbox("Stress Level", ["Low", "Medium", "High"])
#     exercise_frequency = st.selectbox("Exercise Frequency", ["Regularly", "Sometimes", "Rarely"])
#     diet_type = st.selectbox("Diet Type", ["Healthy", "Balanced", "Junk/High Carb"])
#     hemoglobin = st.number_input("Hemoglobin (g/dL)", 5.0, 18.0, 9.8)
#     tsh_level = st.number_input("TSH Level (mIU/L)", 0.1, 20.0, 6.5)
#     sleep_hours = st.number_input("Sleep Hours", 3, 12, 5)

# # BMI Calculation
# bmi = weight / ((height/100)**2)
# st.info(f"📌 Calculated BMI: {round(bmi,2)}")

# st.divider()

# # -------------------------------
# # 🎯 PREDICTION SECTION
# # -------------------------------

# if st.button("🔍 Generate Health Risk Report"):

#     # Create dataframe
#     input_data = pd.DataFrame([{
#         "age": age,
#         "weight": weight,
#         "height": height,
#         "cycle_length": cycle_length,
#         "cycle_regularity": cycle_regularity,
#         "period_duration": period_duration,
#         "acne_severity": acne_severity,
#         "hirsutism": hirsutism,
#         "hair_fall": hair_fall,
#         "fatigue_level": fatigue_level,
#         "stress_level": stress_level,
#         "exercise_frequency": exercise_frequency,
#         "diet_type": diet_type,
#         "hemoglobin": hemoglobin,
#         "tsh_level": tsh_level,
#         "sleep_hours": sleep_hours,
#         "bmi": bmi
#     }])

#     # Encode manually (must match training encoding)
#     categorical_cols = [
#         "cycle_regularity","acne_severity","hirsutism","hair_fall",
#         "fatigue_level","stress_level","exercise_frequency","diet_type"
#     ]

#     for col in categorical_cols:
#         input_data[col] = input_data[col].astype("category").cat.codes

#     # Scale
#     input_scaled = scaler.transform(input_data)

#     # Predict
#     probs = model.predict_proba(input_scaled)

#     diseases = ["PCOS", "Thyroid Disorder", "Anemia"]

#     st.header("🩺 Women’s Health Risk Assessment Report")

#     for i, disease in enumerate(diseases):
#         prob = probs[i][0][1] * 100

#         if prob > 75:
#             level = "🔴 High"
#         elif prob > 50:
#             level = "🟠 Moderate"
#         else:
#             level = "🟢 Low"

#         st.subheader(f"{disease} Risk")
#         st.write(f"**Probability:** {round(prob,2)}%")
#         st.write(f"**Risk Level:** {level}")

#         # Recommendations
#         if disease == "PCOS":
#             st.markdown("""
#             🔎 **Key Factors**
#             - Irregular cycles
#             - High BMI
#             - Acne / Hair growth
            
#             🥗 **Diet Advice**
#             - Avoid sugary drinks & refined carbs
#             - Add high fiber foods
            
#             🏃 **Lifestyle**
#             - 30–40 mins walking
#             - Strength training 3x/week
#             """)

#         if disease == "Thyroid Disorder":
#             st.markdown("""
#             🔎 **Key Factors**
#             - High TSH
#             - Fatigue
#             - Hair fall
            
#             🥗 **Diet Advice**
#             - Selenium rich foods
#             - Avoid ultra-processed food
            
#             🏃 **Lifestyle**
#             - Regular sleep
#             - Moderate exercise
#             """)

#         if disease == "Anemia":
#             st.markdown("""
#             🔎 **Key Factors**
#             - Low Hemoglobin
#             - Fatigue
            
#             🥗 **Diet Advice**
#             - Spinach, dates, pomegranate
#             - Vitamin C rich foods
            
#             🏃 **Lifestyle**
#             - Balanced diet
#             - Avoid junk food
#             """)

#         st.divider()

#     # Overall Score
#     overall_score = np.mean([probs[i][0][1] for i in range(3)]) * 100
#     st.subheader("📊 Overall Menstrual Health Risk Score")
#     st.write(f"Score: {round(overall_score,1)} / 100")

#     if overall_score > 70:
#         st.error("⚠ Strongly Recommended: Consult a gynecologist soon.")
#     elif overall_score > 50:
#         st.warning("⚠ Medical consultation advised.")
#     else:
#         st.success("✅ Currently Low Risk. Maintain healthy lifestyle.")

#     st.divider()

#     st.caption("⚠ Disclaimer: This system is an AI predictive tool and not a medical diagnosis. Always consult a certified healthcare professional.")








################    2      ################

# import streamlit as st
# import pandas as pd
# import numpy as np
# import joblib

# model = joblib.load("womens_health_model.pkl")
# scaler = joblib.load("scaler.pkl")

# st.set_page_config(
#     page_title="Women’s Health Risk Assessment",
#     layout="centered"
# )

# st.title("🩺 Women’s Health Risk Assessment System")
# st.caption("AI-powered predictive screening tool")

# st.divider()

# # -------------------------
# # USER INPUT FORM
# # -------------------------

# with st.form("patient_form"):

#     st.subheader("👩 Patient Details")

#     col1, col2 = st.columns(2)

#     with col1:
#         age = st.number_input("Age",18,50,24)
#         weight = st.number_input("Weight (kg)",40.0,120.0,72.0)
#         height = st.number_input("Height (cm)",140.0,190.0,158.0)
#         cycle_length = st.number_input("Cycle Length (days)",20,60,40)
#         period_duration = st.number_input("Period Duration",2,10,8)

#         cycle_regularity = st.selectbox("Cycle Regularity",
#         ["Regular","Irregular"])

#         acne_severity = st.selectbox("Acne Severity",
#         ["None","Mild","Moderate","Severe"])

#     with col2:

#         hirsutism = st.selectbox("Hair Growth",
#         ["No","Yes"])

#         hair_fall = st.selectbox("Hair Fall",
#         ["No","Yes"])

#         fatigue_level = st.selectbox("Fatigue Level",
#         ["Low","Medium","High"])

#         stress_level = st.selectbox("Stress Level",
#         ["Low","Medium","High"])

#         exercise_frequency = st.selectbox("Exercise Frequency",
#         ["Regularly","Sometimes","Rarely"])

#         diet_type = st.selectbox("Diet Type",
#         ["Healthy","Balanced","Junk/High Carb"])

#         hemoglobin = st.number_input("Hemoglobin",6.0,18.0,9.8)
#         tsh_level = st.number_input("TSH Level",0.1,20.0,6.5)
#         sleep_hours = st.number_input("Sleep Hours",3,12,5)

#     submitted = st.form_submit_button("🔍 Generate Health Report")


# # -------------------------
# # BMI CALCULATION
# # -------------------------

# bmi = weight / ((height/100)**2)
# st.info(f"📌 Calculated BMI: **{round(bmi,2)}**")

# # -------------------------
# # PREDICTION
# # -------------------------

# if submitted:

#     input_data = pd.DataFrame([{
#         "age": age,
#         "weight": weight,
#         "height": height,
#         "cycle_length": cycle_length,
#         "cycle_regularity": cycle_regularity,
#         "period_duration": period_duration,
#         "acne_severity": acne_severity,
#         "hirsutism": hirsutism,
#         "hair_fall": hair_fall,
#         "fatigue_level": fatigue_level,
#         "stress_level": stress_level,
#         "exercise_frequency": exercise_frequency,
#         "diet_type": diet_type,
#         "hemoglobin": hemoglobin,
#         "tsh_level": tsh_level,
#         "sleep_hours": sleep_hours,
#         "bmi": bmi
#     }])

#     cat_cols = [
#         "cycle_regularity","acne_severity","hirsutism","hair_fall",
#         "fatigue_level","stress_level","exercise_frequency","diet_type"
#     ]

#     for c in cat_cols:
#         input_data[c] = input_data[c].astype("category").cat.codes

#     input_scaled = scaler.transform(input_data)

#     probs = model.predict_proba(input_scaled)

#     st.divider()
#     st.header("🩺 Health Risk Report")

#     diseases = ["PCOS","Thyroid Disorder","Anemia"]

#     scores = []

#     for i,d in enumerate(diseases):

#         prob = probs[i][0][1]*100
#         scores.append(prob)

#         st.subheader(d)

#         st.progress(int(prob))

#         st.write(f"**Probability:** {prob:.2f}%")

#         if prob>75:
#             st.error("🔴 High Risk")
#         elif prob>50:
#             st.warning("🟠 Moderate Risk")
#         else:
#             st.success("🟢 Low Risk")

#         # ---------------- PCOS SUGGESTIONS ----------------

#     if d=="PCOS":

#         factors = []

#         if cycle_regularity == "Irregular":
#             factors.append("Irregular menstrual cycles")

#         if bmi > 25:
#             factors.append("Higher BMI")

#         if acne_severity in ["Moderate","Severe"]:
#             factors.append("Acne symptoms")

#         if hirsutism == "Yes":
#             factors.append("Excess hair growth")

#         if factors:
#             st.markdown("**Key Factors Affecting**")
#             for f in factors:
#                 st.write(f"• {f}")
#         else:
#             st.success("Your cycle indicators look healthy. Keep maintaining these habits.")

#         st.markdown("**Diet Advice**")

#         if bmi > 25:
#             st.write("• Reduce refined carbs and sugary drinks")

#         if diet_type == "Junk/High Carb":
#             st.write("• Limit processed snacks and fast food")

#         st.write("• Add high-fiber foods like oats, brown rice and vegetables")
#         st.write("• Include nuts and seeds")

#         st.markdown("**Lifestyle**")

#         if exercise_frequency == "Rarely":
#             st.write("• Start with 30 min brisk walking daily")

#         if stress_level == "High":
#             st.write("• Practice stress reduction (yoga / meditation)")

#         st.write("• Strength training 2-3 times per week")

#         if d=="Thyroid Disorder":

#             factors = []

#             if tsh_level > 4:
#                 factors.append("Higher TSH level")

#             if fatigue_level == "High":
#                 factors.append("High fatigue")

#             if hair_fall == "Yes":
#                 factors.append("Hair fall symptoms")

#             if factors:
#                 st.markdown("**Key Factors Affecting**")
#                 for f in factors:
#                     st.write(f"• {f}")
#             else:
#                 st.success("Thyroid indicators currently look stable.")

#             st.markdown("**Diet Advice**")

#             st.write("• Maintain balanced iodine intake")
#             st.write("• Include selenium rich foods (eggs, nuts)")
#             st.write("• Reduce ultra-processed foods")

#             st.markdown("**Lifestyle**")

#             if sleep_hours < 6:
#                 st.write("• Improve sleep duration (7–8 hours recommended)")

#             st.write("• Moderate regular exercise")

#         if d=="Anemia":

#             factors = []

#             if hemoglobin < 11:
#                 factors.append("Low hemoglobin")

#             if fatigue_level == "High":
#                 factors.append("Fatigue symptoms")

#             if diet_type == "Junk/High Carb":
#                 factors.append("Poor diet pattern")

#             if factors:
#                 st.markdown("**Key Factors Affecting**")
#                 for f in factors:
#                     st.write(f"• {f}")
#             else:
#                 st.success("Iron indicators currently look healthy.")

#             st.markdown("**Diet Advice**")

#             st.write("• Include spinach, lentils, dates and pomegranate")
#             st.write("• Combine iron foods with vitamin C (orange, lemon)")
#             st.write("• Avoid tea/coffee immediately after meals")

#             st.markdown("**Lifestyle**")

#             st.write("• Maintain balanced meals and hydration")

#         st.divider()

#     overall = np.mean(scores)

#     st.subheader("📊 Overall Health Risk Score")

#     st.progress(int(overall))
#     st.write(f"Score: **{overall:.1f} / 100**")

#     if overall>70:
#         st.error("⚠ Strongly Recommended: Consult a gynecologist.")
#     elif overall>50:
#         st.warning("⚠ Medical consultation advised.")
#     else:
#         st.success("✅ Currently Low Risk")

#     st.caption(
#     "⚠ This AI tool is not a medical diagnosis. Please consult a healthcare professional."
# )





###########################  3  ##########################################
# import streamlit as st
# import pandas as pd
# import numpy as np
# import pickle

# # ---------------------------
# # Load trained models
# # ---------------------------

# pcos_model = pickle.load(open("pcos_model.pkl", "rb"))
# thyroid_model = pickle.load(open("thyroid_model.pkl", "rb"))
# anemia_model = pickle.load(open("anemia_model.pkl", "rb"))

# # ---------------------------
# # Page Config
# # ---------------------------

# st.set_page_config(page_title="Women's Health Risk Predictor", layout="wide")

# st.title("🩺 Women's Health Risk Predictor")

# st.markdown("Enter patient details to generate a health risk report.")

# # ---------------------------
# # Patient Input Section
# # ---------------------------

# col1, col2 = st.columns(2)

# with col1:

#     age = st.number_input("Age", 15, 50, 22)

#     weight = st.number_input("Weight (kg)", 30.0, 120.0, 52.0)

#     height = st.number_input("Height (cm)", 120.0, 200.0, 161.0)

#     cycle_length = st.number_input("Cycle Length (days)", 20, 60, 30)

#     period_duration = st.number_input("Period Duration", 1, 10, 5)

#     cycle_regularity = st.selectbox(
#         "Cycle Regularity",
#         ["Regular", "Irregular"]
#     )

#     acne = st.selectbox(
#         "Acne Severity",
#         ["None", "Mild", "Moderate", "Severe"]
#     )


# with col2:

#     hair_growth = st.selectbox(
#         "Hair Growth",
#         ["Yes", "No"]
#     )

#     hair_fall = st.selectbox(
#         "Hair Fall",
#         ["Yes", "No"]
#     )

#     fatigue = st.selectbox(
#         "Fatigue Level",
#         ["Low", "Medium", "High"]
#     )

#     stress = st.selectbox(
#         "Stress Level",
#         ["Low", "Medium", "High"]
#     )

#     exercise = st.selectbox(
#         "Exercise Frequency",
#         ["Regular", "Occasional", "Rarely"]
#     )

#     diet = st.selectbox(
#         "Diet Type",
#         ["Balanced", "Junk", "Vegetarian"]
#     )

#     hemoglobin = st.number_input("Hemoglobin", 5.0, 18.0, 12.5)

#     tsh = st.number_input("TSH Level", 0.1, 10.0, 2.6)

#     sleep = st.number_input("Sleep Hours", 3, 12, 7)


# # ---------------------------
# # BMI Calculation
# # ---------------------------

# height_m = height / 100
# bmi = weight / (height_m ** 2)

# st.info(f"📌 Calculated BMI: {bmi:.2f}")

# # ---------------------------
# # Encode Inputs
# # ---------------------------

# def encode(value, mapping):
#     return mapping.get(value, 0)


# cycle_map = {"Regular":0, "Irregular":1}
# yesno_map = {"No":0, "Yes":1}
# level_map = {"Low":0, "Medium":1, "High":2}
# exercise_map = {"Rarely":0, "Occasional":1, "Regular":2}
# acne_map = {"None":0, "Mild":1, "Moderate":2, "Severe":3}
# diet_map = {"Balanced":0, "Vegetarian":1, "Junk":2}


# # ---------------------------
# # Prediction Button
# # ---------------------------

# if st.button("🔎 Generate Health Report"):

#     input_data = pd.DataFrame([{
#         "age": age,
#         "weight": weight,
#         "height": height,
#         "bmi": bmi,
#         "cycle_length": cycle_length,
#         "period_duration": period_duration,
#         "cycle_regularity": encode(cycle_regularity, cycle_map),
#         "hair_growth": encode(hair_growth, yesno_map),
#         "hair_fall": encode(hair_fall, yesno_map),
#         "fatigue": encode(fatigue, level_map),
#         "stress": encode(stress, level_map),
#         "exercise": encode(exercise, exercise_map),
#         "diet": encode(diet, diet_map),
#         "acne": encode(acne, acne_map),
#         "hemoglobin": hemoglobin,
#         "tsh": tsh,
#         "sleep": sleep
#     }])

#     # ---------------------------
#     # Model Predictions
#     # ---------------------------

#     pcos_prob = pcos_model.predict_proba(input_data)[0][1] * 100
#     thyroid_prob = thyroid_model.predict_proba(input_data)[0][1] * 100
#     anemia_prob = anemia_model.predict_proba(input_data)[0][1] * 100


#     st.subheader("🩺 Health Risk Report")

#     # ---------------------------
#     # PCOS
#     # ---------------------------

#     if pcos_prob < 30:
#         st.success(f"PCOS\nProbability: {pcos_prob:.2f}%\n🟢 Low Risk")
#     elif pcos_prob < 60:
#         st.warning(f"PCOS\nProbability: {pcos_prob:.2f}%\n🟡 Medium Risk")
#     else:
#         st.error(f"PCOS\nProbability: {pcos_prob:.2f}%\n🔴 High Risk")


#     # ---------------------------
#     # Thyroid
#     # ---------------------------

#     if thyroid_prob < 30:
#         st.success(f"Thyroid Disorder\nProbability: {thyroid_prob:.2f}%\n🟢 Low Risk")
#     elif thyroid_prob < 60:
#         st.warning(f"Thyroid Disorder\nProbability: {thyroid_prob:.2f}%\n🟡 Medium Risk")
#     else:
#         st.error(f"Thyroid Disorder\nProbability: {thyroid_prob:.2f}%\n🔴 High Risk")


#     # ---------------------------
#     # Anemia
#     # ---------------------------

#     if anemia_prob < 30:
#         st.success(f"Anemia\nProbability: {anemia_prob:.2f}%\n🟢 Low Risk")
#     elif anemia_prob < 60:
#         st.warning(f"Anemia\nProbability: {anemia_prob:.2f}%\n🟡 Medium Risk")
#     else:
#         st.error(f"Anemia\nProbability: {anemia_prob:.2f}%\n🔴 High Risk")


#     # ---------------------------
#     # Overall Score
#     # ---------------------------

#     overall = (pcos_prob + thyroid_prob + anemia_prob) / 3

#     st.subheader("📊 Overall Health Risk Score")

#     st.write(f"Score: {overall:.1f} / 100")

#     if overall < 40:
#         st.success("✅ Currently Low Risk")
#     elif overall < 70:
#         st.warning("⚠️ Moderate Risk")
#     else:
#         st.error("🚨 High Risk")

#     # ---------------------------
#     # Suggestions
#     # ---------------------------

#     st.subheader("💡 Health Suggestions")

#     suggestions = []

#     if anemia_prob > 60:
#         suggestions.append("Increase iron-rich foods like spinach, dates, and beetroot.")
#         suggestions.append("Consider iron supplements after consulting a doctor.")

#     if thyroid_prob > 60:
#         suggestions.append("Check iodine intake and monitor TSH regularly.")
#         suggestions.append("Reduce processed foods and maintain regular exercise.")

#     if pcos_prob > 60:
#         suggestions.append("Maintain healthy weight and regular exercise.")
#         suggestions.append("Reduce sugar and refined carbs.")

#     if sleep < 6:
#         suggestions.append("Improve sleep habits and aim for 7–8 hours daily.")

#     if stress == "High":
#         suggestions.append("Practice yoga or meditation to manage stress.")

#     if len(suggestions) == 0:
#         suggestions.append("Maintain your current healthy lifestyle.")

#     for s in suggestions:
#         st.write("•", s)


####################   4    ####################

import streamlit as st
import pandas as pd
import numpy as np
import joblib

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

    for c in cat_cols:
        input_data[c] = input_data[c].astype("category").cat.codes

    input_scaled = scaler.transform(input_data)

    probs = model.predict_proba(input_scaled)

    st.divider()
    st.header("🩺 Health Risk Report")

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

