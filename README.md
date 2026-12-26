# Machine Learning From Scratch

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python" alt="Python">
  <img src="https://img.shields.io/badge/Machine%20Learning-Algorithms-orange" alt="Machine Learning">
  <img src="https://img.shields.io/badge/Scikit--Learn-Implementation-F7931E?logo=scikitlearn" alt="Scikit-learn">
  <img src="https://img.shields.io/badge/Status-Learning%20in%20Progress-success" alt="Learning in Progress">
</p>

## Overview

Welcome to my **Machine Learning From Scratch** repository.

This repository documents my journey of learning and implementing Machine Learning algorithms through theoretical concepts, mathematical understanding, Python programming, and practical projects.

The primary objective is to develop a strong foundation in Machine Learning by understanding how algorithms work, implementing them step by step, analyzing datasets, and evaluating model performance.

Each algorithm is organized into dedicated folders containing Jupyter Notebooks, datasets, visualizations, and project documentation.

## Objectives

- Build a strong foundation in Machine Learning.
- Understand the mathematics behind ML algorithms.
- Learn supervised and unsupervised learning techniques.
- Implement algorithms using Python and Scikit-learn.
- Perform Exploratory Data Analysis (EDA).
- Understand data preprocessing and feature engineering.
- Train, evaluate, and optimize machine learning models.
- Apply algorithms to real-world datasets.
- Build practical projects for a professional ML portfolio.

## Repository Structure

The repository is organized by Machine Learning categories, algorithms, and practical projects.

```text
Machine_Learning_From_Scratch/
│
├── 01_Supervised_Learning/
│   │
│   ├── 01_Regression/
│   │   │
│   │   ├── 01_Simple_Linear_Regression/
│   │   │   └── 01_Student_Study_Hours_Prediction/
│   │   │       ├── dataset/
│   │   │       ├── notebooks/
│   │   │       ├── image/
│   │   │       ├── README.md
│   │   │       └── requirements.txt
│   │   │
│   │   ├── 02_Multiple_Linear_Regression/
│   │   ├── 03_Polynomial_Regression/
│   │   ├── 04_Decision_Tree_Regression/
│   │   ├── 05_Random_Forest_Regression/
│   │   ├── 06_Support_Vector_Regression/
│   │   └── 07_Gradient_Boosting_Regression/
│   │
│   ├── 02_Classification/
│   │   ├── 01_Logistic_Regression/
│   │   ├── 02_K_Nearest_Neighbors/
│   │   ├── 03_Decision_Tree_Classification/
│   │   ├── 04_Random_Forest_Classification/
│   │   ├── 05_Support_Vector_Machine/
│   │   ├── 06_Naive_Bayes/
│   │   └── 07_Gradient_Boosting_Classification/
│   │
│   └── 03_Ensemble_Learning/
│       ├── 01_Bagging/
│       ├── 02_Boosting/
│       ├── 03_AdaBoost/
│       ├── 04_Gradient_Boosting/
│       └── 05_XGBoost/
│
├── 02_Unsupervised_Learning/
│   ├── 01_Clustering/
│   ├── 02_Dimensionality_Reduction/
│   └── 03_Association_Rule_Learning/
│
├── 03_Semi_Supervised_Learning/
│
├── 04_Reinforcement_Learning/
│
├── 05_Model_Evaluation_And_Selection/
│
├── 06_Feature_Engineering/
│
└── README.md
```

*Note: The structure represents the planned learning roadmap. Additional algorithms and projects will be added progressively.*

## Machine Learning Roadmap

### 01. Supervised Learning

Supervised Learning uses labeled datasets to learn relationships between input features and target variables.

**Regression Algorithms**

| No. | Algorithm | Status |
|---:|---|---|
| 01 | Simple Linear Regression | Completed |
| 02 | Multiple Linear Regression | Completed |
| 03 | Polynomial Regression | Planned |
| 04 | Decision Tree Regression | Planned |
| 05 | Random Forest Regression | Planned |
| 06 | Support Vector Regression | Planned |
| 07 | Gradient Boosting Regression | Planned |

**Classification Algorithms**

| No. | Algorithm | Status |
|---:|---|---|
| 01 | Logistic Regression | Planned |
| 02 | K-Nearest Neighbors | Planned |
| 03 | Decision Tree Classification | Planned |
| 04 | Random Forest Classification | Planned |
| 05 | Support Vector Machine | Planned |
| 06 | Naive Bayes | Planned |
| 07 | Gradient Boosting Classification | Planned |

### 02. Unsupervised Learning

Unsupervised Learning identifies patterns and structures in unlabeled datasets.

| No. | Topic | Status |
|---:|---|---|
| 01 | K-Means Clustering | Planned |
| 02 | Hierarchical Clustering | Planned |
| 03 | DBSCAN | Planned |
| 04 | Principal Component Analysis (PCA) | Planned |
| 05 | Association Rule Learning | Planned |

### 03. Semi-Supervised Learning

Learning from a combination of labeled and unlabeled data.

**Topics:** Self-training, pseudo-labeling, and semi-supervised classification.

### 04. Reinforcement Learning

Learning through interaction with an environment using rewards and penalties.

**Topics:** Agent, environment, states, actions, rewards, and Q-Learning.

### 05. Model Evaluation & Selection

- Train-Test Split
- Cross-Validation
- Hyperparameter Tuning
- Grid Search
- Randomized Search
- Bias-Variance Tradeoff
- Overfitting and Underfitting

### 06. Feature Engineering

- Missing Value Treatment
- Categorical Encoding
- Feature Scaling
- Standardization and Normalization
- Feature Selection
- Feature Transformation

## Project Documentation Structure

Each algorithm or practical project follows a consistent folder structure.

```text
Algorithm_Project/
│
├── dataset/
│   └── dataset.csv
│
├── notebooks/
│   └── algorithm_implementation.ipynb
│
├── image/
│   └── visualization.png
│
├── README.md
└── requirements.txt
```

Each project notebook may include:

1. Problem Definition
2. Dataset Loading
3. Data Understanding
4. Exploratory Data Analysis
5. Data Preprocessing
6. Feature Engineering
7. Model Implementation
8. Model Training
9. Model Evaluation
10. Predictions and Results
11. Conclusion

## Technologies & Tools

| Category | Tools |
|---|---|
| Programming Language | Python |
| Numerical Computing | NumPy |
| Data Manipulation | Pandas |
| Data Visualization | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn |
| Development Environment | Jupyter Notebook, VS Code |
| Version Control | Git, GitHub |

## Getting Started

**1. Clone the repository**

```bash
git clone https://github.com/Shinde072707/Machine_Learning_From_Scratch.git
```

**2. Navigate to the repository**

```bash
cd Machine_Learning_From_Scratch
```

**3. Install the required libraries**

Install the requirements file available inside the individual project directory.

```bash
pip install -r requirements.txt
```

**4. Launch Jupyter Notebook**

```bash
jupyter notebook
```

**5. Explore the algorithm folders**

Open the relevant project notebook and execute the cells to understand the concepts and implementation.

## Learning Approach

My approach to learning each algorithm is based on the following steps:

- **Understand:** Learn the algorithm's purpose, working principle, and mathematical foundation.
- **Explore:** Analyze datasets and understand relationships between features.
- **Implement:** Write Python code and build the model step by step.
- **Evaluate:** Measure model performance using appropriate evaluation metrics.
- **Visualize:** Interpret results through charts and graphs.
- **Apply:** Solve practical problems using real-world datasets.

## Progress Tracker

| Learning Category | Progress |
|---|---|
| Supervised Learning | In Progress |
| Regression | In Progress |
| Classification | Planned |
| Ensemble Learning | Planned |
| Unsupervised Learning | Planned |
| Semi-Supervised Learning | Planned |
| Reinforcement Learning | Planned |
| Model Evaluation | Planned |
| Feature Engineering | Planned |

## Goals

By completing this repository, I aim to:

- Develop strong Machine Learning fundamentals.
- Understand algorithm mathematics and implementation.
- Gain hands-on experience with real-world datasets.
- Improve model development and evaluation skills.
- Build a structured Machine Learning portfolio.
- Prepare for Machine Learning Engineer and NLP Engineer opportunities.

## Author

**Shubham Shinde**

B.E. Computer Science Engineering

- GitHub: [Shinde072707](https://github.com/Shinde072707)
- Kaggle: [Kaggle Profile](https://www.kaggle.com/)

---

**Learning Machine Learning, one algorithm at a time.**

If you find this repository useful, feel free to ⭐ star it!
