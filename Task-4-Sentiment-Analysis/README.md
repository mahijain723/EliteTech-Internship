# 😊 Sentiment Analysis on Amazon Product Reviews

A Machine Learning and Natural Language Processing (NLP) project that classifies Amazon product reviews as **Positive** or **Negative** using **TF-IDF Vectorization** and **Logistic Regression**.

This project demonstrates the complete machine learning pipeline, including data preprocessing, text cleaning, feature extraction, model training, evaluation, and model serialization.

---

## 🌐 Live Demo

🚀 **Interactive Streamlit Application**

**Live Demo:**  
https://mahijain723-task4-app-xlhi7w.streamlit.app/

---

## 📌 Project Overview

The objective of this project is to build a sentiment analysis model capable of predicting the sentiment of Amazon product reviews.

The notebook covers:

- Data loading and exploration
- Data preprocessing
- Text cleaning
- Sentiment labeling
- Dataset balancing
- TF-IDF Vectorization
- Model training
- Model evaluation
- Saving the trained model

---

## 📂 Dataset

**Dataset:** Amazon Product Reviews

The dataset contains customer reviews along with their ratings.

### Sentiment Labels

- Positive → Rating ≥ 4
- Negative → Rating ≤ 2

Neutral reviews were excluded to build a binary classification model.

---

## 🛠 Technologies Used

- Python
- Jupyter Notebook
- Pandas
- NumPy
- Matplotlib
- Seaborn
- NLTK
- Scikit-learn
- Pickle

---

## 📚 Machine Learning Workflow

1. Load Dataset
2. Data Cleaning
3. Text Preprocessing
4. Remove Stopwords
5. Lemmatization
6. TF-IDF Vectorization
7. Train-Test Split
8. Logistic Regression Model
9. Model Evaluation
10. Save Trained Model

---

## 🧹 Text Preprocessing

The review text is cleaned using the following steps:

- Convert text to lowercase
- Remove punctuation
- Remove numbers
- Remove special characters
- Remove stopwords
- Lemmatization

---

## 🤖 Machine Learning Model

**Algorithm**

- Logistic Regression

**Feature Extraction**

- TF-IDF (Term Frequency – Inverse Document Frequency)

---

## 📈 Model Evaluation

The model was evaluated using:

- Accuracy Score
- Confusion Matrix
- Classification Report

### Model Accuracy

**87%**

---

## 📊 Visualizations

The notebook includes:

- Sentiment Distribution
- Balanced Sentiment Distribution
- Confusion Matrix
- Data Exploration Charts

---

## 💾 Saved Model Files

After training, the following files were generated:

- `sentiment_model.pkl`
- `tfidf_vectorizer.pkl`

These files are used by the deployed Streamlit web application.

---

## 📁 Repository Structure

```text
Sentiment-Analysis-Notebook/
│
├── Sentiment_analysis.ipynb
├── Amazon_review.csv
├── sentiment_distribution.png
├── balanced_sentiment_distribution.png
├── confusion_matrix.png
├── sentiment_model.pkl
├── tfidf_vectorizer.pkl
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🚀 Related Project

An interactive Streamlit dashboard has also been developed for this project.

## ⭐ If you found this project useful, please consider giving it a star!
