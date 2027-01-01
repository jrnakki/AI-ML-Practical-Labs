# AI & ML Practical Labs 🧠

A hands-on learning repository documenting my journey of learning **Artificial Intelligence, Machine Learning, and Data Science** through practical Python implementations.

The goal is to strengthen my programming fundamentals, understand how machine learning algorithms work internally, and gradually build practical AI/ML projects.

## 🎯 Learning Objectives

- Develop practical Python programming skills.
- Understand data collection, preprocessing, and analysis.
- Learn the fundamentals of Machine Learning.
- Implement ML algorithms from scratch.
- Understand how prediction systems work.
- Build projects and maintain a structured GitHub portfolio.

## 📂 Repository Structure

```text
AI_ML_Practical_Labs/
│
└── Activity_1_AI_Data_Science/
    │
    ├── data/
    │   └── students.csv
    │
    └── src/
        ├── generate_students.py
        ├── validate_students.py
        ├── preprocess_students.py
        ├── analyse_students.py
        ├── split_students.py
        ├── gini_calculator.py
        └── decision_tree.py
```

*Note: The repository structure will evolve as more practical activities are completed.*

## 🚀 Activities

### Activity 1: Student Performance Analysis & Prediction System

**Status:** 🟡 In Progress

#### Objective

Develop a basic student performance prediction system that classifies students into two categories:

- `good`
- `poor`

The classification is based on three input features:

| Feature | Description |
|---|---|
| Study Hours | Hours spent studying |
| Attendance | Student attendance percentage |
| Previous Marks | Marks obtained previously |
| Result | Target classification (good/poor) |

#### Dataset

- 100 student records.
- Student IDs ranging from 101 to 200.
- Three input features.
- One target variable (`result`).

#### Concepts Practised So Far

- CSV file handling using Python.
- Reading structured datasets with `csv.DictReader`.
- Loading records into Python lists.
- Data preprocessing and type conversion.
- Separating input features (`X`) and target labels (`Y`).
- Understanding the structure of a machine learning dataset.
- Fundamentals of Gini Impurity and Decision Trees.

#### Current Implementation

The latest completed implementation in `decision_tree.py` includes:

1. `load_dataset(filename)` – Loads student records from a CSV file.
2. `prepare_dataset(students)` – Separates input features (`X`) and target labels (`Y`).

The dataset is currently represented as:

```python
X = [
    [study_hours, attendance, previous_marks],
    ...
]

Y = [
    "good",
    "poor",
    ...
]
```

**Current progress:** Successfully loading all 100 student records and preparing the feature and label lists for the next stage of decision tree implementation.

#### Upcoming Work

- Implement dataset splitting based on feature thresholds.
- Calculate weighted Gini impurity.
- Calculate Information Gain.
- Find the best feature and threshold.
- Build a Decision Tree classifier.
- Test the prediction system using student data.

## 🛠️ Technologies & Tools

Currently used:

- Python
- CSV module
- Git & GitHub

Additional libraries and technologies will be introduced as they become relevant to the learning curriculum.

## 📈 Learning Approach

This repository follows a practical, step-by-step learning approach:

1. Understand the concept.
2. Implement it using Python.
3. Test the implementation.
4. Debug and improve the code.
5. Document the learning process.
6. Build progressively more advanced projects.

## 🎓 About

I am a B.Tech Information Technology student working towards becoming an **AI Engineer**, with a focus on Machine Learning, Deep Learning, Large Language Models, and practical AI applications.

This repository represents my hands-on learning journey, from Python fundamentals to building machine learning and AI systems.

---

**Learning by building. Improving by implementing. Growing into an AI Engineer.** 🚀
