import streamlit as st
from core.income_calc import estimate_net_monthly
from core.broke_meter import broke_score

st.set_page_config(page_title="Broke-O-Meter", page_icon="💸", layout="centered")
st.title("💸 Broke-O-Meter")
st.write("The brutally honest financial reality-check you didn’t ask for.")

# =======================
# INCOME SECTION
# =======================

mode = st.radio("How do you want to provide your income?", [
    "I already know my monthly take-home",
    "Calculate it for me (hourly wage → taxes)",
])

if mode == "I already know my monthly take-home":
    net_monthly_income = st.number_input("Monthly Net Income ($):", min_value=0.0)
else:
    hourly = st.number_input("Hourly Wage:", min_value=0.0)
    hours = st.number_input("Hours per Week:", min_value=1, value=40)
    freq = st.selectbox("Pay Frequency:", ["Weekly", "Biweekly"])
    filing = st.selectbox("Filing Status:", ["single", "married"])
    state = st.selectbox("State / Territory:", [
        "Puerto Rico", "Texas", "Florida", "California", "None / No State Tax"
    ])

    if st.button("Estimate Income"):
        result = estimate_net_monthly(hourly, hours, freq, filing, state)
        net_monthly_income = result["net_monthly"]

        st.subheader("Income Breakdown")
        st.write(f"**Annual Gross:** ${result['gross_annual']:.2f}")
        st.write(f"**Federal Tax:** ${result['federal_tax']:.2f}")
        st.write(f"**FICA:** ${result['fica']:.2f}")
        st.write(f"**State Tax:** ${result['state_tax']:.2f}")
        st.write(f"**Net Monthly:** **${result['net_monthly']:.2f}**")
    else:
        net_monthly_income = 0

# =======================
# EXPENSE SECTION
# =======================

st.subheader("Your Monthly Expenses")

expenses = st.number_input("Total Monthly Expenses ($):", min_value=0.0)

if net_monthly_income > 0 and expenses > 0:
    score = broke_score(net_monthly_income, expenses)

    st.subheader("🔥 Broke-O-Meter Result")
    st.metric(label="Your Broke Score", value=int(score))

    if score < 20:
        st.success("You're good, baller.")
    elif score < 50:
        st.info("You're chill... for now.")
    elif score < 80:
        st.warning("Heavy breathing intensifies 💀")
    else:
        st.error("Bro... you are *astronomically* broke.")
