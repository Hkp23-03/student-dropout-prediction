# Student Dropout Risk Prediction

A machine learning web app that predicts a student's dropout risk from their academic performance and financial status, built for [internship name] — Education Data Mining domain.

## Problem

Educational institutions lose students to dropout every year. This project flags at-risk students early using their semester-wise academic performance, so advisors can intervene before it's too late.

## Dataset

UCI "Predict Students' Dropout and Academic Success" dataset — 4,424 students, 35 features (academic, demographic, and socio-economic), originally a 3-class target (Dropout/Enrolled/Graduate), simplified here to binary (Dropout vs Not Dropout) for early-warning purposes.

Source: https://www.kaggle.com/datasets/thedevastator/higher-education-predictors-of-student-retention (mirrors the UCI "Predict Students' Dropout and Academic Success" dataset, DOI: 10.24432/C5MC89)

## Approach

1. Cleaned column names and confirmed no missing values.
2. Collapsed the 3-class target into binary (Dropout / Not Dropout).
3. Trained a `RandomForestClassifier` (300 trees, `class_weight="balanced"` to handle class imbalance).
4. Evaluated with a confusion matrix and classification report (macro-F1, since accuracy alone hides how well the model catches actual dropouts).
5. Built a Flask web app so an advisor can enter a student's key stats and get an instant risk score.

## Results

| Metric | Dropout class | Not Dropout class |
|---|---|---|
| Precision | 0.87 | 0.87 |
| Recall | 0.70 | 0.95 |
| F1-score | 0.78 | 0.91 |

**Overall accuracy: 87%**

![Confusion Matrix](static/images/confusion_matrix.png)

## What drives the prediction

Semester academic performance dominates — approved units and grades in both semesters are by far the strongest predictors, well ahead of demographic factors.

![Feature Importance](static/images/feature_importance.png)

## Project Structure