"""Web page: enter customer details, see the chance of leaving.  Run: streamlit run app.py"""
import joblib
import pandas as pd
import streamlit as st

model = joblib.load("model.joblib")

st.title("Customer Churn Predictor")
st.caption("Trained on synthetic practice data")

tenure = st.slider("Months with company", 1, 72, 12)
bill = st.number_input("Monthly bill (Rs)", 500, 6000, 2500)
calls = st.slider("Support calls", 0, 10, 1)
contract = st.selectbox("Contract", ["Monthly", "One year", "Two year"])
internet = st.selectbox("Internet", ["Fiber", "DSL", "None"])

if st.button("Predict"):
    row = pd.DataFrame([{"tenure_months": tenure, "monthly_bill": bill, "support_calls": calls,
                         "contract": contract, "internet": internet}])
    chance = model.predict_proba(row)[0, 1]
    st.metric("Chance of leaving", f"{chance:.0%}")
    if chance >= 0.5:
        st.error("High risk: offer a discount or follow up.")
    else:
        st.success("Low risk.")
