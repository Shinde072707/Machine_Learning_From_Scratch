# Student Study Hours Prediction | Simple Linear Regression

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python" alt="Python">
  <img src="https://img.shields.io/badge/Scikit--Learn-Linear%20Regression-orange?logo=scikitlearn" alt="Scikit-learn">
  <img src="https://img.shields.io/badge/ML-Supervised%20Learning-success" alt="Supervised Learning">
  <img src="https://img.shields.io/badge/Status-Completed-brightgreen" alt="Completed">
</p>

## 1. Project Overview

A machine learning regression project that predicts students' examination scores based on the number of hours they study.

This project implements **Simple Linear Regression** using Python and Scikit-learn to understand the relationship between study time and academic performance.

The project follows an end-to-end machine learning workflow, including data exploration, preprocessing, visualization, model development, evaluation, and prediction.

## 2. Problem Statement

Can we predict a student's examination score based on the number of hours they study?

The objective is to build a regression model that learns the relationship between study hours and examination scores and uses that relationship to estimate scores for new inputs.

## 3. Dataset Description

| Attribute | Details |
|---|---|
| Dataset | Student Study Hours |
| Source | Kaggle |
| Features | 1 independent variable |
| Target | Examination Score |
| Input Feature | Hours |
| Target Variable | Scores |
| Problem Type | Regression |
| Learning Type | Supervised Learning |

**Dataset Source:** [Student Study Hours – Kaggle](https://www.kaggle.com/datasets/himanshunakrani/student-study-hours)

## 4. Tools & Technologies

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Manipulation | NumPy, Pandas |
| Data Visualization | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn |
| Development Environment | Jupyter Notebook |
| Version Control | Git & GitHub |

## 5. Repository Structure

```text
Machine_Learning_From_Scratch/
│
└── 01_Supervised_Learning/
    └── 01_Regression/
        └── 01_Simple_Linear_Regression/
            └── 01_Student_Study_Hours_Prediction/
                │
                ├── dataset/
                │   └── student_scores.csv
                │
                ├── notebooks/
                │   └── student_scores_prediction.ipynb
                │
                ├── image/
                │   ├── correlation_heatmap.png
                │   ├── hours_boxplot.png
                │   ├── hours_distribution.png
                │   ├── regression_line.png
                │   ├── scatter_plot.png
                │   ├── scores_boxplot.png
                │   ├── scores_distribution.png
                │   ├── actual_vs_predicted.png
                │   └── residual_plot.png
                │
                ├── README.md
                └── requirements.txt
```

## 6. Machine Learning Workflow

The project follows these development stages:

1. **Data Collection:** Obtained the student study-hours dataset from Kaggle.
2. **Data Understanding:** Examined dataset dimensions, columns, data types, and statistical summaries.
3. **Exploratory Data Analysis:** Performed univariate and bivariate analysis to understand feature distributions and relationships.
4. **Data Preprocessing:** Checked missing values, duplicate records, data types, and outliers using the IQR method.
5. **Feature Selection:** Selected `Hours` as the independent variable and `Scores` as the dependent variable.
6. **Train-Test Split:** Divided the dataset into 80% training and 20% testing data.
7. **Model Development:** Trained a Simple Linear Regression model using Scikit-learn.
8. **Model Evaluation:** Evaluated predictions using regression performance metrics.
9. **Prediction:** Generated examination score predictions for new study-hour inputs.

## 7. Exploratory Data Analysis

### 7.1 Univariate Analysis

Analyzed individual feature distributions using histograms and boxplots.

**Hours Distribution**

![Hours Distribution](image/hours_distribution.png)

**Scores Distribution**

![Scores Distribution](image/scores_distribution.png)

### 7.2 Outlier Analysis

Used boxplots and the Interquartile Range (IQR) method to examine potential outliers.

**Hours Boxplot**

![Hours Boxplot](image/hours_boxplot.png)

**Scores Boxplot**

![Scores Boxplot](image/scores_boxplot.png)

### 7.3 Bivariate Analysis

Investigated the relationship between study hours and examination scores.

**Study Hours vs Examination Scores**

![Scatter Plot](image/scatter_plot.png)

**Correlation Heatmap**

![Correlation Heatmap](image/correlation_heatmap.png)

## 8. Model Development

### Algorithm: Simple Linear Regression

Simple Linear Regression models the linear relationship between one independent variable and one dependent variable.

**Mathematical Equation:**

\[
y = mx + c
\]

Where:

- \(y\) = Predicted examination score
- \(x\) = Number of study hours
- \(m\) = Regression coefficient (slope)
- \(c\) = Intercept

### Implementation

```python
from sklearn.linear_model import LinearRegression

# Initialize the model
model = LinearRegression()

# Train the model
model.fit(X_train, y_train)

# Generate predictions
y_pred = model.predict(X_test)
```

### Model Configuration

| Parameter | Value |
|---|---|
| Algorithm | Linear Regression |
| Training Size | 80% |
| Testing Size | 20% |
| Random State | 42 |
| Input Features | 1 |
| Target Variable | Scores |

## 9. Model Evaluation

The model was evaluated using four standard regression metrics.

### Performance Results

| Evaluation Metric | Result |
|---|---:|
| Mean Absolute Error (MAE) | 3.37 |
| Mean Squared Error (MSE) | 17.01 |
| Root Mean Squared Error (RMSE) | 4.12 |
| R² Score | 0.9709 |

### Performance Interpretation

- **MAE:** The average absolute difference between actual and predicted scores is approximately 3.37 marks.
- **MSE:** The average squared prediction error is approximately 17.01.
- **RMSE:** The square root of MSE is approximately 4.12 marks.
- **R² Score:** The model explains approximately 97.09% of the variation in examination scores in the test dataset.

## 10. Model Visualization

### 10.1 Regression Line

Visualizes the linear relationship between study hours and examination scores.

![Regression Line](image/regression_line.png)

### 10.2 Actual vs Predicted Values

Compares the actual examination scores with the model's predicted scores.

![Actual vs Predicted](image/actual_vs_predicted.png)

### 10.3 Residual Analysis

Visualizes the prediction errors to examine the residual patterns of the regression model.

![Residual Plot](image/residual_plot.png)

## 11. Key Learnings

Through this project, I gained practical experience in:

- Understanding the fundamentals of Simple Linear Regression.
- Performing exploratory data analysis.
- Applying data preprocessing techniques.
- Understanding correlation and linear relationships.
- Implementing model training using Scikit-learn.
- Evaluating regression models using multiple metrics.
- Visualizing regression predictions and residuals.
- Making predictions using unseen input data.
- Organizing machine learning projects for GitHub.

## 12. Installation & Execution

**Clone the repository**

```bash
git clone https://github.com/Shinde072707/Machine_Learning_From_Scratch.git
```

**Navigate to the project directory**

```bash
cd Machine_Learning_From_Scratch/01_Supervised_Learning/01_Regression/01_Simple_Linear_Regression/01_Student_Study_Hours_Prediction
```

**Install dependencies**

```bash
pip install -r requirements.txt
```

**Launch Jupyter Notebook**

```bash
jupyter notebook
```

Open the following notebook:

`notebooks/student_scores_prediction.ipynb`

Run the notebook cells to reproduce the analysis and model results.

## 13. Conclusion

This project demonstrates the application of Simple Linear Regression to predict students' examination scores using study hours.

The trained model achieved an R² score of 0.9709 on the test dataset, indicating that it captures a strong linear relationship between the input feature and target variable.

The project provided practical experience with the complete regression workflow, from data exploration and preprocessing to model training, evaluation, and prediction.

## 14. Author

**Shubham Shinde**

B.E. Computer Science Engineering

- **GitHub:** [Shinde072707](https://github.com/Shinde072707)
- **Kaggle:** [Kaggle Profile](https://www.kaggle.com/)

---

*Part of the Machine Learning From Scratch repository — a structured collection of machine learning algorithms, implementations, and practical projects.*

