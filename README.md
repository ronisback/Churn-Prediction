<<<<<<< HEAD
# 📊 Telco Customer Churn Prediction

An end-to-end Machine Learning project that predicts whether a telecommunications customer is likely to discontinue their service. The project involves data preprocessing, exploratory data analysis, feature engineering, model training, and performance evaluation to identify the most effective classification model.

## 🎯 Project Objective

Customer churn is a major challenge for telecommunications companies. Acquiring new customers is often more expensive than retaining existing ones.

The primary objective of this project is to build a predictive machine learning system that identifies customers who are likely to churn, helping businesses take proactive customer retention strategies.

## 📁 Project Structure

```text
customer_churn_prediction/
│
├── Data/
│   └── telco_customer_churn.csv
│
├── Models/
│   ├── logistic_regression.pkl
│   ├── random_forest.pkl
│   └── xgb_model.pkl
│
├── notebooks/
│   └── customer_churn_analysis.ipynb
│
├── app.py
├── requirements.txt
├── pyproject.toml
├── README.md
└── .gitignore
```

## 🛠️ Technologies & Libraries

- **Programming Language:** Python
- **Data Manipulation:** Pandas, NumPy
- **Data Visualization:** Matplotlib, Seaborn
- **Machine Learning:** Scikit-learn, XGBoost
- **Model Serialization:** Joblib
- **Web Application:** Streamlit
- **Package Management:** uv

## 🔍 Project Workflow

The project follows a complete end-to-end machine learning pipeline:

1. **Data Collection:** Load the Telco Customer Churn dataset.
2. **Exploratory Data Analysis (EDA):** Analyze customer demographics, account information, service usage, and churn distribution.
3. **Data Preprocessing:** Handle missing values, convert categorical variables, and prepare numerical features.
4. **Feature Engineering:** Transform and prepare relevant features for model training.
5. **Model Development:** Train multiple classification algorithms.
6. **Model Evaluation:** Compare model performance using classification evaluation metrics.
7. **Model Selection:** Identify the best-performing model based on evaluation results.
8. **Model Deployment:** Save trained models and integrate the selected model into a Streamlit application.

## 🤖 Machine Learning Models

Three classification algorithms were implemented and compared:

| Algorithm | Description |
|---|---|
| Logistic Regression | A baseline classification algorithm |
| Random Forest | An ensemble learning algorithm based on multiple decision trees |
| XGBoost | A gradient boosting-based ensemble algorithm |

### Model Comparison

After training and evaluating all three models, Random Forest achieved the best overall performance among the tested models.

<text-placeholder/>

**Selected Model: Random Forest**

Random Forest was selected as the final model based on its comparative performance during model evaluation.

## 📈 Evaluation Metrics

The models were evaluated using the following classification metrics:

- Accuracy
- Precision
- Recall
- F1-Score
- Confusion Matrix
- ROC-AUC Score

These metrics help assess the models' ability to identify customers who are likely to churn.

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/customer-churn-prediction.git

cd customer-churn-prediction
```

### 2. Install uv

If you haven't installed uv:

```bash
pip install uv
```

### 3. Create Virtual Environment

```bash
uv sync
```

### 4. Activate Virtual Environment

**Windows:**

```bash
.venv\Scripts\activate
```

### 5. Run the Streamlit Application

```bash
uv run streamlit run app.py
```

The application will open in your default browser.

## 💡 Business Applications

This machine learning solution can help telecommunications companies:

- Identify customers with a high probability of churn.
- Understand customer behavior and churn patterns.
- Develop targeted customer retention campaigns.
- Improve customer satisfaction.
- Reduce customer acquisition and retention costs.

## 🔮 Future Improvements

- Hyperparameter optimization and cross-validation.
- Model explainability using SHAP.
- Probability-based customer risk segmentation.
- More advanced ensemble models.
- Integration with real-time customer data.
- Deployment through a cloud platform.

## 👨‍💻 Author

**Ron**

Computer Science & Engineering | Data Science & Machine Learning Enthusiast

- GitHub: [Your GitHub Profile](https://github.com/your-username)
- LinkedIn: [Your LinkedIn Profile](https://linkedin.com/in/your-profile)

---

⭐ If you find this project useful, consider giving the repository a star!
=======
# Churn-Prediction
>>>>>>> 35d363af40542c1b1866685aa3dacd4453a70714
