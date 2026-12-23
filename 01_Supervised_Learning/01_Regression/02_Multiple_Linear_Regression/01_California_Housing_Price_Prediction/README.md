# 🏡 California Housing Price Prediction

### Multiple Linear Regression | Machine Learning Project

<p align="center">
  <img src="image/multiple_linear_regression_overview.png" alt="California Housing Price Prediction Overview" width="850">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Scikit--learn-Machine%20Learning-orange?logo=scikitlearn&logoColor=white" alt="Scikit-learn">
  <img src="https://img.shields.io/badge/Model-Multiple%20Linear%20Regression-success" alt="Model">
  <img src="https://img.shields.io/badge/Status-Completed-brightgreen" alt="Status">
</p>

---

## 📌 Overview

California Housing Price Prediction is a supervised Machine Learning regression project developed to estimate median house values in California using multiple housing and demographic features.

The project demonstrates an end-to-end Machine Learning workflow, including data exploration, preprocessing, feature scaling, model development, performance evaluation, visualization, and deployment using Streamlit.

## ✨ Project Highlights

| Component | Details |
|---|---|
| Problem Type | Supervised Learning – Regression |
| Algorithm | Multiple Linear Regression |
| Dataset | California Housing Dataset |
| Dataset Size | 20,640 records |
| Input Features | 8 |
| Target Variable | Median House Value |
| Feature Scaling | StandardScaler |
| Evaluation Metrics | MAE, MSE, RMSE, R² |

## 📊 Model Performance

**Test Dataset Results**

| Evaluation Metric | Score |
|---|---:|
| Mean Absolute Error (MAE) | 0.5332 |
| Mean Squared Error (MSE) | 0.5559 |
| Root Mean Squared Error (RMSE) | 0.7456 |
| R² Score | **57.58%** |

**Model Interpretation:** The model explains approximately 57.58% of the variation in median house values on the test dataset. These results provide a baseline for further model optimization.

## 📁 Dataset Description

**Dataset:** California Housing Dataset  
**Source:** `sklearn.datasets.fetch_california_housing()`

The dataset contains information about housing districts in California.

- Total observations: 20,640
- Independent variables: 8
- Dependent variable: `Median_House_Value`

### Input Features

| Feature | Description |
|---|---|
| Median_Income | Median income of households |
| Median_House_Age | Median age of houses |
| Average_Rooms | Average rooms per household |
| Average_Bedrooms | Average bedrooms per household |
| Population | Block group population |
| Average_Occupants | Average household occupancy |
| Latitude | Geographical latitude |
| Longitude | Geographical longitude |

**Target Variable:** `Median_House_Value`

*Note: Target values are expressed in units of $100,000.*

## 🛠️ Technology Stack

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white">
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white">
  <img src="https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge">
  <img src="https://img.shields.io/badge/Seaborn-4C72B0?style=for-the-badge">
  <img src="https://img.shields.io/badge/Scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white">
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white">
  <img src="https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white">
</p>

## 🔄 Project Workflow

1. Dataset Collection and Understanding
2. Data Inspection and Cleaning
3. Exploratory Data Analysis (EDA)
4. Data Preprocessing
5. Feature Selection and Train-Test Split
6. Feature Scaling using StandardScaler
7. Multiple Linear Regression Model Training
8. Model Evaluation and Visualization
9. Model Saving using Joblib
10. Streamlit Application Development

## 📈 Exploratory Data Analysis

### 1. Univariate Analysis

<img src="image/univariate_analysis.png" width="850" alt="Univariate Analysis">

### 2. Outlier Analysis

<img src="image/univariate_boxplots.png" width="850" alt="Univariate Boxplots">

### 3. Bivariate Analysis

<img src="image/bivariate_feature_vs_target.png" width="850" alt="Bivariate Feature vs Target Analysis">

### 4. Multivariate Analysis

<img src="image/multivariate_pairplot.png" width="850" alt="Multivariate Pair Plot">

### 5. Correlation Analysis

<img src="image/multivariate_correlation_heatmap.png" width="850" alt="Correlation Heatmap">

### 6. 3D Feature Visualization

<img src="image/multivariate_3d_scatter.png" width="850" alt="3D Feature Scatter Plot">

## 🤖 Model Evaluation and Diagnostics

### 1. Actual vs Predicted Values

<img src="image/actual_vs_predicted.png" width="850" alt="Actual vs Predicted Values">

### 2. Residual Analysis

<img src="image/residual_plot.png" width="850" alt="Residual Analysis">

### 3. Feature Coefficient Analysis

<img src="image/feature_coefficients.png" width="850" alt="Feature Coefficient Analysis">

## 🌐 Streamlit Web Application

The trained Multiple Linear Regression model is integrated into an interactive Streamlit application.

**Application Features:**
- User-friendly interface
- Eight input parameters
- Real-time house price prediction
- Pre-trained model and scaler loading

Run the application locally:

```bash
streamlit run app.py
```

## 📂 Project Structure

```text
01_California_Housing_Price_Prediction/
│
├── dataset/
│   ├── cleaned_california_housing.csv
│   └── outlier_analysis.csv
│
├── image/
│   ├── actual_vs_predicted.png
│   ├── bivariate_feature_vs_target.png
│   ├── feature_coefficients.png
│   ├── house_logo.png
│   ├── multiple_linear_regression_overview.png
│   ├── multivariate_3d_scatter.png
│   ├── multivariate_correlation_heatmap.png
│   ├── multivariate_pairplot.png
│   ├── residual_plot.png
│   ├── univariate_analysis.png
│   └── univariate_boxplots.png
│
├── model/
│   ├── model.pkl
│   └── scaler.pkl
│
├── notebook/
│   ├── california_housing_eda.ipynb
│   └── california_housing_multiple_linear_regression.ipynb
│
├── .streamlit/
│   └── config.toml
│
├── app.py
├── requirements.txt
└── README.md
```

## 🚀 Getting Started

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/Shinde072707/Machine_Learning_From_Scratch.git
```

### 2. Navigate to the Project Directory

```bash
cd Machine_Learning_From_Scratch/01_Supervised_Learning/01_Regression/02_Multiple_Linear_Regression/01_California_Housing_Price_Prediction
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Streamlit Application

```bash
streamlit run app.py
```

The application will open in your default web browser.

## 🚀 Deployment

The Streamlit application can be deployed using Streamlit Community Cloud.

1. Push the project to GitHub.
2. Connect your GitHub account to Streamlit Community Cloud.
3. Select the `Machine_Learning_From_Scratch` repository.
4. Select the `main` branch.
5. Set the application file path to:

```text
01_Supervised_Learning/01_Regression/02_Multiple_Linear_Regression/01_California_Housing_Price_Prediction/app.py
```

6. Click Deploy.

## 🔮 Future Improvements

- Polynomial Feature Engineering
- Ridge and Lasso Regression
- Decision Tree Regression
- Random Forest Regression
- Gradient Boosting Regression
- Hyperparameter Optimization
- Model Performance Comparison

## 🎯 Learning Outcomes

- Understanding Supervised Machine Learning.
- Implementing Multiple Linear Regression.
- Performing Data Cleaning and EDA.
- Applying Feature Scaling.
- Evaluating Regression Models.
- Saving and Loading Models using Joblib.
- Developing Interactive ML Applications using Streamlit.
- Managing Machine Learning projects with Git and GitHub.

## 👨‍💻 Author

**Shubham Shinde**

Computer Science Engineering Student | Machine Learning Enthusiast

<p>
  <a href="https://github.com/Shinde072707">
    <img src="https://img.shields.io/badge/GitHub-Shinde072707-181717?style=for-the-badge&logo=github" alt="GitHub Profile">
  </a>
  <a href="https://www.kaggle.com/shindeshubhamgajanan">
    <img src="https://img.shields.io/badge/Kaggle-Profile-20BEFF?style=for-the-badge&logo=kaggle&logoColor=white" alt="Kaggle Profile">
  </a>
</p>

---

<p align="center">
  ⭐ If you find this project useful, consider giving the repository a star!
</p>

<p align="center">
  <b>Part of Machine_Learning_From_Scratch — A Hands-on Machine Learning Portfolio.</b>
</p>