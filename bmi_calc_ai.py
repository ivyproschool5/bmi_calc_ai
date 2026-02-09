import google.generativeai as genai
import streamlit as st

genai.configure(api_key=st.secrets["GOOGLE_API_KEY"])

model = genai.GenerativeModel("gemini-2.5-flash")

st.title("AI based BMI Calculator - Know your health!")

# Collect user inputs with proper constraints
name = st.text_input("Enter your name:")
weight = st.number_input("Enter your weight (kg):", min_value=1.0, max_value=500.0, value=70.0, step=0.5)
height = st.slider("Enter your height (cm):", min_value=50, max_value=250, value=170)
age = st.number_input("Enter your age:", min_value=1, max_value=150, value=25, step=1)
gender = st.selectbox("Select your gender:", ["Male", "Female", "Other"])


def classify_bmi(bmi_value):
    if bmi_value < 18.5:
        return "Underweight", "warning"
    elif bmi_value < 25:
        return "Normal weight", "success"
    elif bmi_value < 30:
        return "Overweight", "warning"
    else:
        return "Obese", "error"


# Calculate BMI
height_m = height / 100
bmi = round(weight / (height_m ** 2), 2)
category, status = classify_bmi(bmi)

st.subheader(f"{name or 'Your'} BMI: {bmi}")
if status == "success":
    st.success(f"Category: {category}")
elif status == "warning":
    st.warning(f"Category: {category}")
else:
    st.error(f"Category: {category}")

# Only call the AI when the user explicitly requests it
if st.button("Get AI Health Analysis"):
    prompt = (
        f"You are an expert nutritionist. Provide a brief, personalized health assessment "
        f"based on the following data:\n"
        f"- Name: {name or 'User'}\n"
        f"- Height: {height} cm\n"
        f"- Weight: {weight} kg\n"
        f"- Age: {age}\n"
        f"- Gender: {gender}\n"
        f"- BMI: {bmi} ({category})\n\n"
        f"Include: 1) BMI interpretation, 2) Dietary suggestions, 3) Exercise recommendations. "
        f"Keep it concise and actionable."
    )

    try:
        with st.spinner("Generating your personalized health analysis..."):
            response = model.generate_content(prompt)
        st.markdown(response.text)
    except Exception as e:
        st.error(f"Could not generate analysis. Please try again. Error: {e}")
