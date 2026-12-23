# 📊 Customer Churn Prediction System

An interactive Machine Learning web application that predicts whether a customer is likely to leave a service or continue using it. The application analyzes customer information and provides churn probability, risk levels, and recommended retention actions.

## 🚀 Live Demo

**[Click here to use the Customer Churn Prediction App](https://customer-churn-prediction-finalyearproject2027.streamlit.app/)**

## 📌 Project Overview

Customer churn is a major challenge for businesses because losing existing customers can affect revenue and business growth.

This project uses a pre-trained Machine Learning model to predict customer churn based on customer-related information such as tenure, satisfaction score, complaints, order history, and app usage.

The application provides:
- Customer churn prediction.
- Churn probability in percentage.
- Customer risk classification.
- Suggested customer retention actions.
- Interactive web interface.

## ✨ Features

- **Customer Information Input:** Enter customer details through an interactive interface.
- **Churn Prediction:** Predict whether a customer is likely to churn or stay.
- **Probability Score:** Display the estimated churn probability.
- **Risk Classification:** Categorize customers into Low, Medium, and High Risk.
- **Retention Recommendations:** Provide suggested actions based on the predicted risk.
- **Interactive Dashboard:** Simple and user-friendly Streamlit interface.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning model |
| Joblib | Loading the trained model |
| Streamlit | Web application development |

## 📂 Project Structure

```text
customer-churn-prediction/
│
├── app.py
├── customer_churn_model (1).pkl
├── requirements.txt
├── README.md
└── index.html
```

## ⚙️ Installation and Setup

Follow these steps to run the project locally.

**1. Clone the repository**

```bash
git clone https://github.com/Rajankr-25/customer-churn-prediction.git
```

**2. Navigate to the project directory**

```bash
cd customer-churn-prediction
```

**3. Create a virtual environment (optional)**

```bash
python -m venv venv
```

**4. Activate the virtual environment**

Windows:

```bash
venv\Scripts\activate
```

**5. Install the required dependencies**

```bash
pip install -r requirements.txt
```

**6. Run the Streamlit application**

```bash
streamlit run app.py
```

The application will open in your browser.

## 📊 How It Works

1. Enter customer information in the application.
2. Click the **Predict Churn** button.
3. The trained Machine Learning model processes the customer information.
4. The application predicts whether the customer is likely to churn or stay.
5. It displays the churn probability and risk category.
6. It provides a recommended retention action.

## 🎯 Risk Classification

| Churn Probability | Risk Level |
|---|---|
| Below 40% | 🟢 Low Risk |
| 40% – 69.99% | 🟡 Medium Risk |
| 70% and above | 🔴 High Risk |

## 🌐 Deployment

The application is deployed using **Streamlit Community Cloud**.

Live Application:  
https://customer-churn-prediction-finalyearproject2027.streamlit.app/

## 🔮 Future Improvements

- Add interactive data visualizations.
- Improve model performance through hyperparameter tuning.
- Include feature importance analysis.
- Add customer segmentation.
- Develop a batch prediction feature for multiple customers.

## 👨‍💻 Author

**Rajan Kumar**

- GitHub: [Rajankr-25](https://github.com/Rajankr-25)
- LinkedIn: [Rajan Kumar](https://www.linkedin.com/in/rajan-kumar-bb2155281/)

---

⭐ If you find this project useful, consider giving the repository a star!
