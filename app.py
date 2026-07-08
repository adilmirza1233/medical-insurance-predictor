import streamlit as st
import joblib
import time
model = joblib.load("insurance_model.pkl")
st.set_page_config(
    page_title="Insurance Cost Predictor",
    page_icon="🏥",
    layout="centered"
)





st.sidebar.success("🤖 Machine Learning Project")
st.sidebar.info(
    "Predicts medical insurance charges using a Linear Regression model."
)

st.sidebar.markdown("---")

st.sidebar.write("📊 Algorithm")
st.sidebar.success("Linear Regression")

st.sidebar.write("👨‍💻 Developer")
st.sidebar.info("Mirza Adil")



st.title("🏥 Medical Insurance Cost Predictor")

st.write("This App Predicts The Medical Insurance Cost Based On User Inputs")
st.write("Please Enter The Following Details To Predict The Insurance Cost")

st.divider()

col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Age", min_value=18, max_value=100, value=25)

with col2:
    sex = st.selectbox("Gender", ["Male", "Female"])
    
    
col3, col4 = st.columns(2)

with col3:
    bmi = st.number_input("BMI", min_value=10.0, max_value=60.0, value=25.0)

with col4:
    children = st.number_input("Children", min_value=0, max_value=10, value=0)
    
    
    
col5, col6 = st.columns(2)

with col5:
    smoker = st.selectbox("Smoker", ["Yes", "No"])

with col6:
    region = st.selectbox(
        "Region",
        ["Northeast", "Northwest", "Southeast", "Southwest"]
    )

if st.button("🔍 Predict Insurance Cost"):

    # 1. Gender convert
    if sex == "Male":
        sex = 1
    else:
        sex = 0

    # 2. Smoker convert
    if smoker == "Yes":
        smoker = 1
    else:
        smoker = 0

    # 3. Region convert
    region_northwest = 0
    region_southeast = 0
    region_southwest = 0

    if region == "Northwest":
        region_northwest = 1
    elif region == "Southeast":
        region_southeast = 1
    elif region == "Southwest":
        region_southwest = 1

    # 4. Ab print karo
    st.write(age)
    st.write(sex)
    st.write(bmi)
    st.write(children)
    st.write(smoker)
    st.write(region_northwest)
    st.write(region_southeast)
    st.write(region_southwest)
    
    input_data = [[
    age,
    sex,
    bmi,
    children,
    smoker,
    region_northwest,
    region_southeast,
    region_southwest
]]
    with st.spinner("Predicting..."):
        time.sleep(2)
    prediction=model.predict(input_data)
    st.metric(
    label="Predicted Insurance Cost",
    value=f"₹ {prediction[0]:,.2f}"
)
    st.success(f"Estimated Insurance Charges: ₹ {prediction[0]:,.2f}")
    st.balloons()
    st.snow()
    st.info("This prediction is based on the trained Machine Learning model.")
    
    st.divider()

    st.caption("Developed by Mirza Adil ❤️ | Machine Learning Project")