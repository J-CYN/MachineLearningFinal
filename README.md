# Diabetes Prediction Using Different Models

DS 4021 – Machine Learning

Group Members: Rashi Adhikari, Izra (Jamal) Abudiab, and Mustafa Ali

## Project Overview

This project compares machine learning models for predicting diabetes status using the BRFSS 2015 Diabetes Health Indicators Dataset, with particular emphasis on identifying prediabetes.

The project includes descriptive analysis, individual model training and optimization, and final evaluation on a held-out reporting dataset.

Dataset: [Diabetes Health Indicators Dataset](https://www.kaggle.com/datasets/alexteboul/diabetes-health-indicators-dataset)

## 1. Software and Platform

- Programming Language: Python 3.13.9
- Development Environment: Visual Studio Code and Jupyter Notebook
- Operating System: macOS (Darwin)
- Python Packages:
  - pandas
  - numpy
  - scikit-learn
  - matplotlib
  - seaborn
  - PyTorch (torch)


## 2. Map of Documentation

### Repository Structure

```text
MachineLearningFinal/
├── README.md
├── TrainTestSplit.py
├── Data/
│   ├── diabetes_012_health_indicators_BRFSS2015.csv
│   ├── train.csv
│   └── reporting.csv
├── NOTEBOOKS/
│   ├── descriptive_analysis.ipynb
│   ├── student1.ipynb
│   ├── student2.ipynb
│   ├── student3.ipynb
│   └── final_evaluation.ipynb
├── OUTPUT/
│   ├── student3_nn_cv_results.csv
│   ├── student3_nn_best_summary.csv
│   └── student3_nn_*.png (figures)
└── final_report.pdf
```

### Repository Contents

- **Data:** Original dataset, training set, and held-out reporting set.
- **NOTEBOOKS:** Descriptive analysis, individual modeling notebooks,
  and final reporting-set evaluation.
- **OUTPUT:** Additional figures and tables, if stored separately.
- **TrainTestSplit.py:** Script used to create the training and reporting sets.
- **final_report.pdf:** Summary of the methodology, results, and findings.
- **README.md:** Project documentation and group member responsibilities.

## 3. Group Member Responsibilities

| Group Member | Assigned Models | Group Responsibilities |
|---|---|---|
| Rashi Adhikari (Student 1) | L2-Regularized Logistic Regression and Linear SVM (`NOTEBOOKS/student1.ipynb`) | Descriptive analysis and README |
| Izra (Jamal) Abudiab (Student 2) | Bagging and Boosting (`NOTEBOOKS/student2.ipynb`) | Final reporting-set evaluation |
| Mustafa Ali (Student 3) | Neural Network implemented in PyTorch (`NOTEBOOKS/student3.ipynb`) | Final report |
