# 📊 Advertising Sales Prediction | Multiple Linear Regression

> An end-to-end Machine Learning project that predicts product sales based on advertising expenditure across TV, Radio, and Newspaper marketing channels.

**Project Status:** Completed ✅

---

## 🚀 Live Application

**Streamlit Web App:** [Advertising Sales Prediction](YOUR_STREAMLIT_APP_URL)

---

## 1. Project Overview

Advertising plays an important role in influencing product sales. Businesses need to understand how advertising investments across different marketing channels affect sales performance.

This project uses **Multiple Linear Regression** to predict product sales based on advertising expenditure across three channels:

- TV Advertising
- Radio Advertising
- Newspaper Advertising

The project covers the complete Machine Learning workflow, from data collection and exploratory data analysis to model training, evaluation, serialization, and Streamlit deployment.

## 2. Project Objectives

- Analyze the relationship between advertising expenditure and product sales.
- Understand the impact of different advertising channels.
- Build a Multiple Linear Regression model.
- Predict product sales using advertising budgets.
- Evaluate model performance using regression metrics.
- Develop an interactive web application using Streamlit.

## 3. Dataset Description

The project uses the Advertising dataset containing **200 observations and 4 columns**.

| Feature | Description |
|---|---|
| TV | Advertising expenditure on TV |
| Radio | Advertising expenditure on Radio |
| Newspaper | Advertising expenditure on Newspaper |
| Sales | Product sales (Target Variable) |

**Independent Variables:** TV, Radio, Newspaper

**Dependent Variable:** Sales

## 4. Technologies & Libraries

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Manipulation | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn |
| Model Serialization | Joblib |
| Web Application | Streamlit |
| Development Environment | Jupyter Notebook, VS Code |

## 5. Machine Learning Workflow

1. **Data Collection & Inspection** – Load and understand the dataset.
2. **Data Cleaning** – Check missing values, duplicate records, and inconsistencies.
3. **Exploratory Data Analysis (EDA)** – Analyze distributions, outliers, and feature relationships.
4. **Data Preprocessing** – Separate features and target, split the dataset, and apply StandardScaler.
5. **Model Training** – Train a Multiple Linear Regression model.
6. **Model Testing** – Generate predictions on unseen test data.
7. **Model Evaluation** – Evaluate model performance using regression metrics.
8. **Residual Analysis** – Analyze residual distribution and prediction errors.
9. **Model Serialization** – Save the trained model and scaler using Joblib.
10. **Web Application Development** – Build an interactive prediction interface using Streamlit.
11. **Deployment** – Deploy the application using Streamlit Community Cloud.

## 6. Model Development

**Algorithm:** Multiple Linear Regression

The model estimates sales using the following equation:

\[
Sales = \beta_0 + \beta_1(TV) + \beta_2(Radio) + \beta_3(Newspaper)
\]

Where:

- β₀ = Intercept
- β₁ = TV coefficient
- β₂ = Radio coefficient
- β₃ = Newspaper coefficient

**Preprocessing:**
- Train-test split: 80:20
- Random State: 42
- Feature Scaling: StandardScaler
- Target variable: Sales (not scaled)

## 7. Model Evaluation

The model was evaluated on the test dataset using the following regression metrics.

| Evaluation Metric | Result |
|---|---:|
| Mean Absolute Error (MAE) | 1.4608 |
| Mean Squared Error (MSE) | 3.1741 |
| Root Mean Squared Error (RMSE) | 1.7816 |
| R² Score | 0.8994 |

### Key Results

- Achieved an R² Score of approximately **89.94%**.
- The model explains approximately 89.94% of the variation in sales on the test dataset.
- RMSE indicates a prediction error scale of approximately 1.78 sales units.

## 8. Streamlit Web Application

The project includes an interactive web application that allows users to enter advertising budgets and generate sales predictions.

### Application Features

- Modern dashboard interface.
- Interactive budget sliders for TV, Radio, and Newspaper.
- Advertising investment summary.
- One-click sales prediction.
- Estimated sales result display.
- Integration with the saved Machine Learning model and scaler.

**Live Application:** [Open Streamlit App](YOUR_STREAMLIT_APP_URL)

## 9. Project Structure

```text
Advertising-Sales-Prediction/
│
├── dataset/
│   └── advertising.csv
│
├── model/
│   ├── model.pkl
│   └── scaler.pkl
│
├── notebooks/
│   └── Advertising_Sales_Prediction.ipynb
│
├── app.py
├── README.md
└── requirements.txt
```

## 10. Installation & Execution

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the Project Directory

```bash
cd Advertising-Sales-Prediction
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Streamlit Application

```bash
streamlit run app.py
```

The application will open in your default browser.

## 11. Model Artifacts

| File | Description |
|---|---|
| `model.pkl` | Trained Multiple Linear Regression model |
| `scaler.pkl` | Fitted StandardScaler object |

These files are loaded by the Streamlit application to generate predictions without retraining the model.

## 12. Key Learnings

- Understanding the complete Machine Learning workflow.
- Performing Exploratory Data Analysis.
- Handling outliers and analyzing feature relationships.
- Implementing Multiple Linear Regression.
- Applying StandardScaler correctly.
- Evaluating regression models using performance metrics.
- Performing residual analysis.
- Saving and loading trained ML models using Joblib.
- Building interactive Machine Learning applications using Streamlit.

## 13. Author

**Shubham Shinde**

B.E. Computer Science Engineering  
Aspiring Data Scientist | Machine Learning Engineer

- **GitHub:** [Shinde072707](https://github.com/Shinde072707)
- **Kaggle:** [shindeshubhamgajanan](https://www.kaggle.com/shindeshubhamgajanan)

---

⭐ If you find this project useful, consider giving this repository a star!

*Developed as part of my Machine Learning learning journey.*