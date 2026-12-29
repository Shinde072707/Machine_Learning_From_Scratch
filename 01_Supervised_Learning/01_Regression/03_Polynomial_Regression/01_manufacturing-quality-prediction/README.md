# 🏭 Manufacturing Quality Prediction Using Polynomial Regression

## 📌 Project Overview

This project focuses on predicting manufacturing product quality using **Polynomial Regression**, a supervised machine learning technique used to capture nonlinear relationships between manufacturing parameters and product quality.

The project analyzes the influence of temperature, pressure, material fusion, and material transformation on the final Quality Rating.

It includes data preprocessing, exploratory data analysis (EDA), feature engineering, polynomial feature transformation, model training, and performance evaluation.

## 🎯 Project Objectives

- Analyze manufacturing parameters and their relationship with product quality.
- Perform Univariate, Bivariate, and Multivariate Analysis.
- Detect and handle outliers using the IQR method.
- Understand nonlinear relationships between independent variables and the target.
- Implement Polynomial Regression.
- Evaluate model performance using regression metrics and cross-validation.

## 📂 Dataset Information

| Property | Description |
|---|---|
| Dataset | Manufacturing Quality Dataset |
| Problem Type | Supervised Learning |
| ML Task | Regression |
| Input Features | 5 |
| Target Variable | Quality Rating |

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
- Performed descriptive statistical analysis.

### 2. Data Cleaning and Preprocessing

- Checked missing values.
- Examined duplicate records.
- Applied the Interquartile Range (IQR) method for outlier detection.
- Investigated outliers in the Temperature × Pressure feature.
- Retained target-variable observations.

### 3. Exploratory Data Analysis (EDA)

#### A. Univariate Analysis

Analyzed individual feature distributions using histograms, distribution plots, and boxplots.

![Univariate Analysis](image/univariate_analysis.webp)

#### B. Outlier Detection

Used boxplots to identify potential outliers in numerical features.

![Outlier Detection](image/univariate_boxplot.webp)

#### C. Bivariate Analysis

Analyzed relationships between individual manufacturing parameters and Quality Rating using scatter plots.

![Bivariate Analysis](image/Bivariate%20Analysis%20-%20Features%20vs%20Quality%20Control.webp)

#### D. Multivariate Analysis

Performed correlation analysis and pairwise feature relationship analysis.

**Correlation Heatmap**

![Correlation Heatmap](image/multivariate_correlation_heatmap.webp)

**Pairplot Analysis**

![Pairplot Analysis](image/multivariate_pairplot.webp)

### 4. Feature Engineering

Analyzed the manufacturing interaction and material metrics:

- Temperature × Pressure
- Material Fusion Metric
- Material Transformation Metric

These features help represent relationships between manufacturing parameters.

### 5. Polynomial Feature Transformation

Applied `PolynomialFeatures` to generate polynomial combinations of the input features.

- Polynomial Degree: 3
- Generated higher-order features.
- Captured nonlinear patterns and feature interactions.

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

Evaluated model performance using:

- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)
- R² Score
- 5-Fold Cross-Validation

## 📊 Model Performance

### R² Score

| Evaluation | R² Score |
|---|---:|
| Training R² | 0.9969 |
| Testing R² | 0.9968 |
| Mean Cross-Validation R² | 0.9967 |
| Cross-Validation Standard Deviation | 0.000427 |

The model achieved consistent training, testing, and cross-validation R² scores, indicating strong predictive performance on the evaluated data.

## 💡 Key Findings

Based on the correlation analysis:

- Temperature has a negative correlation with Quality Rating (-0.46).
- Pressure has almost no linear correlation with Quality Rating (0.01).
- Material Fusion Metric has a negative correlation with Quality Rating (-0.51).
- Material Transformation Metric has a negative correlation with Quality Rating (-0.58).
- Temperature and Material Fusion Metric have a strong positive correlation (0.97).
- Material Fusion and Material Transformation Metrics are highly correlated (0.98).

Polynomial Regression was used to model the nonlinear relationships in the manufacturing dataset.

## 🧠 Skills Demonstrated

- Data Cleaning and Preprocessing
- Exploratory Data Analysis (EDA)
- Statistical Analysis
- Outlier Detection using IQR
- Feature Engineering
- Correlation Analysis
- Polynomial Regression
- Feature Scaling
- Model Evaluation
- Cross-Validation
- Machine Learning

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
