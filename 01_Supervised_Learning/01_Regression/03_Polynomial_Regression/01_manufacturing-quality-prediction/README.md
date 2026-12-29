# 🏭 Manufacturing Quality Prediction Using Polynomial Regression

## 📌 Project Overview

This project focuses on predicting manufacturing product quality using **Polynomial Regression**, a supervised machine learning algorithm that helps capture nonlinear relationships between manufacturing parameters and product quality.

The objective is to analyze manufacturing parameters such as temperature, pressure, material fusion, and material transformation to understand their impact on the final quality rating.

The project covers data preprocessing, exploratory data analysis (EDA), feature engineering, polynomial feature transformation, model training, and performance evaluation.

## 🎯 Project Objectives

- Analyze the relationship between manufacturing parameters and product quality.
- Perform Univariate, Bivariate, and Multivariate Analysis.
- Identify and handle outliers using the IQR method.
- Understand nonlinear relationships between independent variables and the target.
- Implement Polynomial Regression.
- Evaluate model performance using regression metrics and cross-validation.

## 📂 Dataset Information

| Information | Details |
|---|---|
| Dataset Size | 3,957 rows |
| Total Features | 5 Independent Features |
| Target Variable | Quality Rating |
| Problem Type | Supervised Learning |
| ML Task | Regression |

### Features Description

| Feature | Description |
|---|---|
| Temperature (°C) | Manufacturing temperature |
| Pressure (kPa) | Manufacturing pressure |
| Temperature × Pressure | Interaction between temperature and pressure |
| Material Fusion Metric | Material fusion characteristics |
| Material Transformation Metric | Material transformation characteristics |
| Quality Rating | Target variable |

## 🛠️ Technologies & Libraries

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn
- Jupyter Notebook

## 🔍 Project Workflow

### 1. Data Loading and Inspection

- Loaded the manufacturing dataset.
- Examined dataset shape and structure.
- Checked data types and missing values.
- Checked duplicate records.
- Performed statistical analysis.

### 2. Data Cleaning and Preprocessing

- Checked missing values.
- Examined duplicate records.
- Applied the Interquartile Range (IQR) method for outlier detection.
- Removed outliers from the `Temperature × Pressure` feature.
- Retained target-variable observations.

### 3. Exploratory Data Analysis (EDA)

#### A. Univariate Analysis

Analyzed individual feature distributions using:
- Histograms
- Distribution plots
- Boxplots

![Univariate Analysis](image/univariate_analysis.webp)

#### B. Outlier Detection

Used boxplots to identify potential outliers in numerical features.

![Outlier Detection](image/univariate_boxplot.webp)

#### C. Bivariate Analysis

Analyzed relationships between manufacturing parameters and Quality Rating using scatter plots.

![Bivariate Analysis](image/bivariate_analysis.webp)

#### D. Multivariate Analysis

Performed:
- Correlation heatmap
- Pairplot analysis
- Feature relationship analysis
- Multicollinearity investigation

**Correlation Heatmap**

![Correlation Heatmap](image/multivariate_correlation_heatmap.webp)

**Pairplot Analysis**

![Pairplot Analysis](image/multivariate_pairplot.webp)

### 4. Feature Engineering

Used manufacturing interaction and material metrics to represent relationships between manufacturing parameters.

- Temperature × Pressure
- Material Fusion Metric
- Material Transformation Metric

### 5. Polynomial Feature Transformation

Applied `PolynomialFeatures` to generate polynomial combinations of the input features.

- Polynomial Degree: 3
- Captures nonlinear relationships.
- Generates interaction and higher-order features.

### 6. Model Training

Implemented Polynomial Regression using:

1. Polynomial Feature Transformation
2. Feature Scaling using StandardScaler
3. Linear Regression

**Train-Test Split:**
- Training Data: 80%
- Testing Data: 20%
- Random State: 42

### 7. Model Evaluation

Evaluated the model using:

- Training R² Score
- Testing R² Score
- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)
- 5-Fold Cross-Validation

## 📊 Model Performance

| Evaluation Metric | Result |
|---|---:|
| Training R² Score | 0.9969 |
| Testing R² Score | 0.9968 |
| Mean CV R² Score | 0.9967 |
| CV Standard Deviation | 0.000427 |

The model achieved consistent training, testing, and cross-validation R² scores, indicating strong predictive performance on the evaluated dataset.

## 💡 Key Findings

- Temperature has a negative correlation with Quality Rating (-0.46).
- Pressure has almost no linear correlation with Quality Rating (0.01).
- Material Fusion Metric has a negative correlation with Quality Rating (-0.51).
- Material Transformation Metric has a negative correlation with Quality Rating (-0.58).
- Temperature and Material Fusion Metric have a strong positive correlation (0.97).
- Material Fusion and Material Transformation Metrics are highly correlated (0.98).
- Polynomial feature transformation helps capture nonlinear patterns.

## 🧠 Skills Demonstrated

- Data Cleaning and Preprocessing
- Exploratory Data Analysis
- Statistical Analysis
- Outlier Detection using IQR
- Feature Engineering
- Correlation Analysis
- Polynomial Regression
- Feature Scaling
- Model Evaluation
- Cross-Validation
- Machine Learning Pipeline Development

## 🔗 Project Links

**Kaggle Notebook:**

[Manufacturing Quality Prediction Using Polynomial Regression](https://www.kaggle.com/code/shindeshubhamgajanan/manufacturing-quality-prediction-using-polynomial)

**GitHub Repository:**

[Machine Learning From Scratch](https://github.com/Shinde072707/Machine_Learning_From_Scratch)

## 👨‍💻 Author

**Shubham Shinde**

- GitHub: [Shinde072707](https://github.com/Shinde072707)
- Kaggle: [shindeshubhamgajanan](https://www.kaggle.com/shindeshubhamgajanan)

---

⭐ If you find this project useful, feel free to explore the repository and share your feedback.
