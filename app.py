import streamlit as st
import pandas as pd
import joblib


# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="📊",
    layout="wide"
)


# --------------------------------------------------
# Load Model
# --------------------------------------------------

@st.cache_resource
def load_model():
    return joblib.load("customer_churn_model (1).pkl")


model = load_model()


# --------------------------------------------------
# Title
# --------------------------------------------------

st.title("📊 Customer Churn Prediction System")

st.write(
    "Enter customer information below to predict "
    "the probability of customer churn."
)


# --------------------------------------------------
# Customer Information
# --------------------------------------------------

st.subheader("👤 Customer Information")

col1, col2, col3 = st.columns(3)


# Column 1
with col1:

    tenure = st.number_input(
        "Tenure",
        min_value=0.0,
        value=1.0,
        step=1.0
    )

    login_device = st.selectbox(
        "Preferred Login Device",
        ["Mobile Phone", "Computer", "Phone"]
    )

    city_tier = st.selectbox(
        "City Tier",
        [1, 2, 3]
    )

    warehouse_to_home = st.number_input(
        "Warehouse To Home",
        min_value=0.0,
        value=15.0,
        step=1.0
    )

    payment_mode = st.selectbox(
        "Preferred Payment Mode",
        [
            "Debit Card",
            "Credit Card",
            "E wallet",
            "UPI",
            "COD",
            "CC",
            "Cash on Delivery"
        ]
    )

    gender = st.selectbox(
        "Gender",
        ["Male", "Female"]
    )


# Column 2
with col2:

    hour_spend = st.number_input(
        "Hours Spent On App",
        min_value=0.0,
        value=3.0,
        step=1.0
    )

    devices = st.number_input(
        "Number Of Devices Registered",
        min_value=1,
        value=3,
        step=1
    )

    order_category = st.selectbox(
        "Preferred Order Category",
        [
            "Laptop & Accessory",
            "Mobile Phone",
            "Fashion",
            "Mobile",
            "Grocery",
            "Others"
        ]
    )

    satisfaction = st.slider(
        "Satisfaction Score",
        min_value=1,
        max_value=5,
        value=3
    )

    marital_status = st.selectbox(
        "Marital Status",
        [
            "Married",
            "Single",
            "Divorced"
        ]
    )

    number_address = st.number_input(
        "Number Of Addresses",
        min_value=0,
        value=4,
        step=1
    )


# Column 3
with col3:

    complain = st.selectbox(
        "Complaint",
        [0, 1],
        format_func=lambda x:
            "Yes" if x == 1 else "No"
    )

    order_hike = st.number_input(
        "Order Amount Hike From Last Year (%)",
        min_value=0.0,
        value=15.0,
        step=1.0
    )

    coupon_used = st.number_input(
        "Coupons Used",
        min_value=0.0,
        value=1.0,
        step=1.0
    )

    order_count = st.number_input(
        "Order Count",
        min_value=0.0,
        value=2.0,
        step=1.0
    )

    days_since_order = st.number_input(
        "Days Since Last Order",
        min_value=0.0,
        value=3.0,
        step=1.0
    )

    cashback = st.number_input(
        "Cashback Amount",
        min_value=0.0,
        value=150.0,
        step=1.0
    )


# --------------------------------------------------
# Prediction
# --------------------------------------------------

st.divider()

if st.button(
    "🔮 Predict Churn",
    use_container_width=True
):

    input_data = pd.DataFrame({

        "Tenure": [tenure],

        "PreferredLoginDevice": [login_device],

        "CityTier": [city_tier],

        "WarehouseToHome": [warehouse_to_home],

        "PreferredPaymentMode": [payment_mode],

        "Gender": [gender],

        "HourSpendOnApp": [hour_spend],

        "NumberOfDeviceRegistered": [devices],

        "PreferedOrderCat": [order_category],

        "SatisfactionScore": [satisfaction],

        "MaritalStatus": [marital_status],

        "NumberOfAddress": [number_address],

        "Complain": [complain],

        "OrderAmountHikeFromlastYear": [order_hike],

        "CouponUsed": [coupon_used],

        "OrderCount": [order_count],

        "DaySinceLastOrder": [days_since_order],

        "CashbackAmount": [cashback]
    })


    # Prediction
    prediction = model.predict(input_data)[0]

    probability = model.predict_proba(
        input_data
    )[0][1]

    churn_percentage = probability * 100


    # --------------------------------------------------
    # Result
    # --------------------------------------------------

    st.subheader("🎯 Prediction Result")


    if prediction == 1:

        st.error(
            "⚠️ Customer is likely to CHURN"
        )

    else:

        st.success(
            "✅ Customer is likely to STAY"
        )


    st.metric(
        "Churn Probability",
        f"{churn_percentage:.2f}%"
    )


    # Risk Level
    if churn_percentage >= 70:

        risk = "🔴 High Risk"

        action = (
            "Immediate retention action recommended. "
            "Consider offering personalized discounts, "
            "priority support, or targeted engagement."
        )

    elif churn_percentage >= 40:

        risk = "🟡 Medium Risk"

        action = (
            "Customer shows moderate churn risk. "
            "Increase engagement and monitor customer "
            "satisfaction."
        )

    else:

        risk = "🟢 Low Risk"

        action = (
            "Customer currently has a low churn risk. "
            "Continue regular engagement and maintain "
            "a positive customer experience."
        )


    st.write("### Churn Risk")

    st.info(risk)

    st.write("### 💡 Recommended Action")

    st.write(action)


    # --------------------------------------------------
    # Probability Bar
    # --------------------------------------------------

    st.write("### Churn Probability")

    st.progress(
        min(probability, 1.0)
    )