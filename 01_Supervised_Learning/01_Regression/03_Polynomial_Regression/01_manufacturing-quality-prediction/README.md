# 🏭 Manufacturing Quality Prediction Using Polynomial Regression

## 📌 Project Overview

This project focuses on predicting manufacturing product quality using **Polynomial Regression**, a machine learning technique capable of capturing nonlinear relationships between manufacturing parameters and product quality.

The objective is to analyze manufacturing parameters such as temperature, pressure, material fusion, and material transformation to understand their impact on the final quality rating.

The project includes data cleaning, exploratory data analysis (EDA), feature engineering, polynomial feature transformation, model training, and performance evaluation.

## 🎯 Project Objectives

- Analyze the relationship between manufacturing parameters and product quality.
- Perform univariate, bivariate, and multivariate analysis.
- Identify and handle outliers using the IQR method.
- Understand nonlinear relationships between independent variables and the target.
- Build a Polynomial Regression model.
- Evaluate model performance using regression metrics and cross-validation.

## 📂 Dataset Information

- **Dataset Size:** 3,957 rows
- **Total Columns:** 6
- **Problem Type:** Supervised Machine Learning
- **ML Task:** Regression
- **Target Variable:** Quality Rating

### Features Description

| Feature | Description |
|---|---|
| Temperature (°C) | Manufacturing temperature |
| Pressure (kPa) | Manufacturing pressure |
| Temperature × Pressure | Interaction between temperature and pressure |
| Material Fusion Metric | Measures material fusion characteristics |
| Material Transformation Metric | Measures material transformation characteristics |
| Quality Rating | Target variable representing product quality |

## 🛠️ Technologies & Libraries Used

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn
- Jupyter Notebook / Kaggle

## 🔍 Project Workflow

### 1. Data Loading and Inspection

- Loaded the manufacturing dataset.
- Examined dataset dimensions and structure.
- Checked data types and missing values.
- Identified duplicate records.
- Performed initial statistical analysis.

### 2. Data Cleaning and Preprocessing

- Checked missing values.
- Examined duplicate records.
- Applied the Interquartile Range (IQR) method for outlier detection.
- Removed 6 outliers from the `Temperature × Pressure` feature.
- Retained target-variable outliers.

### 3. Exploratory Data Analysis (EDA)

#### A. Univariate Analysis

Analyzed individual feature distributions using:
- Histograms
- Distribution plots
- Boxplots

#### B. Bivariate Analysis

Examined relationships between individual manufacturing parameters and Quality Rating using scatter plots.

#### C. Multivariate Analysis

Performed:
- Correlation heatmap
- Pairplot analysis
- Feature relationship analysis
- Multicollinearity investigation

### 4. Feature Engineering

Used existing manufacturing interaction and material metrics:

- Temperature × Pressure
- Material Fusion Metric
- Material Transformation Metric

These features help capture relationships between manufacturing parameters.

### 5. Polynomial Feature Transformation

Applied `PolynomialFeatures` to transform the original input features into polynomial combinations.

**Polynomial Degree:** 3

This allows Linear Regression to learn more complex nonlinear relationships between input variables and the target.

### 6. Model Training

Implemented a machine learning pipeline consisting of:

1. Polynomial Feature Transformation
2. Feature Scaling using StandardScaler
3. Linear Regression

**Train-Test Split:**
- Training: 80%
- Testing: 20%
- Random State: 42

The scaler was fitted using training data only to prevent data leakage.

### 7. Model Evaluation

Evaluated the regression model using:

- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)
- R² Score
- 5-Fold Cross-Validation

## 📊 Model Performance

| Evaluation Metric | Result |
|---|---:|
| Training R² Score | 0.9969 |
| Testing R² Score | 0.9968 |
| MAE | 0.5578 |
| RMSE | 0.7230 |
| Mean Cross-Validation R² | 0.9967 |
| CV Standard Deviation | 0.000427 |

The model achieved a high R² score on both training and testing datasets, with consistent cross-validation performance.

## 📈 Visualizations

The following visualizations were created during exploratory data analysis.

### 1. Univariate Analysis

Examined individual feature distributions and their statistical characteristics.

![Univariate Analysis](images/univariate_analysis.webp)

### 2. Outlier Detection

Used boxplots to identify potential outliers in manufacturing features and Quality Rating.

![Outlier Detection](images/univariate_boxplot.webp)

### 3. Bivariate Analysis

Analyzed the relationships between manufacturing features and Quality Rating.

![Bivariate Analysis](images/bivariate_analysis.webp)

### 4. Correlation Heatmap

Analyzed correlations between manufacturing parameters and identified strong relationships among certain independent variables.

![Correlation Heatmap](images/multivariate_correlation_heatmap.webp)

### 5. Pairplot Analysis

Visualized pairwise relationships and nonlinear patterns between manufacturing parameters and Quality Rating.

![Pairplot Analysis](images/multivariate_pairplot.webp)

## 💡 Key Findings

- Temperature has a negative correlation with Quality Rating (-0.46).
- Pressure has almost no linear correlation with Quality Rating (0.01).
- Material Fusion Metric has a negative correlation with Quality Rating (-0.51).
- Material Transformation Metric has a negative correlation with Quality Rating (-0.58).
- Temperature and Material Fusion Metric have a strong positive correlation (0.97).
- Material Fusion and Material Transformation Metrics are highly correlated (0.98).
- Polynomial feature transformation helps capture nonlinear relationships in the dataset.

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

## 🔗 Project Link

**Kaggle Notebook:**  
[Manufacturing Quality Prediction Using Polynomial Regression](https://www.kaggle.com/code/shindeshubhamgajanan/manufacturing-quality-prediction-using-polynomial)

## 👨‍💻 Author

**Shubham Shinde**

- GitHub: [Shinde072707](https://github.com/Shinde072707)
- Kaggle: [shindeshubhamgajanan](https://www.kaggle.com/shindeshubhamgajanan)

---

⭐ If you find this project useful, feel free to explore the repository and share your feedback.