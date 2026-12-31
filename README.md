# SMS Spam Detection

**An end-to-end machine learning application for detecting SMS spam using Natural Language Processing (NLP), TF-IDF, and Logistic Regression.**

<p align="center">
  <a href="https://smith-spam-detection.streamlit.app/">
    <img src="https://img.shields.io/badge/Live%20Demo-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Live Demo"/>
  </a>
  <a href="https://github.com/Gedion48/sms-spam-detection">
    <img src="https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub"/>
  </a>
</p>

---

## Overview

SMS spam is commonly used for unwanted advertising, fraudulent offers, and phishing attempts.

This project implements a machine learning solution that analyzes SMS text and classifies messages into two categories:

- **Ham:** Legitimate messages.
- **Spam:** Unwanted or potentially fraudulent messages.

The application uses TF-IDF to transform text into numerical features and Logistic Regression to classify messages. Users can enter a message through an interactive Streamlit interface and receive a prediction with its associated model probability.

## Live Demo

**[Try the SMS Spam Detection Application](https://smith-spam-detection.streamlit.app/)**

Enter an SMS message and get an instant classification.

---

## Model Performance

The model was evaluated on a held-out test dataset containing 1,034 messages.

| Evaluation Metric | Result |
|---|---:|
| Accuracy | 96% |
| Spam Precision | 96% |
| Spam Recall | 75% |
| Spam F1-Score | 84% |

### Confusion Matrix

| Actual / Predicted | Ham | Spam |
|---|---:|---:|
| Ham | 899 | 4 |
| Spam | 33 | 98 |

### Understanding the Results

- **899 True Negatives:** Legitimate messages correctly classified as ham.
- **98 True Positives:** Spam messages correctly identified.
- **4 False Positives:** Legitimate messages incorrectly classified as spam.
- **33 False Negatives:** Spam messages incorrectly classified as legitimate.

The model achieves 96% accuracy and demonstrates strong spam precision. However, its 75% spam recall indicates that some spam messages are still missed.

Improving spam recall while maintaining good precision is an important direction for future development.

---

## Machine Learning Pipeline

The application uses a Scikit-learn Pipeline that combines text feature extraction and classification.

```text
             SMS Message
                  |
                  v
          TF-IDF Vectorizer
                  |
                  v
       Numerical Text Features
                  |
                  v
        Logistic Regression
                  |
                  v
          Classification
                  |
           +------+------+
           |             |
           v             v
          Ham           Spam
```

### Key Concepts

**1. TF-IDF (Term Frequency-Inverse Document Frequency)**

Converts text messages into numerical feature vectors. It gives greater importance to words that are informative within a message and less importance to words that appear frequently across the dataset.

**2. Logistic Regression**

A supervised classification algorithm that learns patterns from labeled SMS messages and predicts whether a new message belongs to the ham or spam class.

**3. Scikit-learn Pipeline**

Combines TF-IDF vectorization and Logistic Regression into a single workflow, ensuring that the text preprocessing and classification steps remain consistent during training and prediction.

---

## Dataset

This project uses the **SMS Spam Collection Dataset** from the UCI Machine Learning Repository.

- Original dataset: 5,572 messages.
- Duplicate records removed: 403.
- Final dataset: 5,169 unique messages.
- Ham messages: 4,516.
- Spam messages: 653.

The original dataset contains labeled SMS messages categorized as ham or spam.

**Dataset source:** [UCI Machine Learning Repository – SMS Spam Collection](https://archive.ics.uci.edu/dataset/228/sms+spam+collection)

### Data Preparation

- Checked for missing values.
- Identified and removed duplicate records.
- Checked for messages associated with conflicting labels.
- Separated message text (`X`) and target labels (`y`).
- Used an 80/20 stratified train-test split.
- Preserved the original class distribution.

The dataset is imbalanced, with legitimate messages representing the majority class. This was considered when selecting evaluation metrics.

---

## Technologies

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data manipulation and exploration |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Scikit-learn | Machine learning and evaluation |
| TF-IDF | Text feature extraction |
| Logistic Regression | Classification |
| Joblib | Model serialization |
| Streamlit | Interactive web application |
| Jupyter Notebook | Data exploration and experimentation |

---

## Project Structure

```text
sms-spam-detection/
│
├── data/
│   └── SMSSpamCollection
│
├── notebooks/
│   └── 01_data_exploration.ipynb
│
├── models/
│   └── spam_detector.pkl
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Run Locally

### Prerequisites

- Python installed.
- Git installed.

### 1. Clone the repository

```cmd
git clone https://github.com/Gedion48/sms-spam-detection.git
```

### 2. Navigate into the project

```cmd
cd sms-spam-detection
```

### 3. Create a virtual environment

```cmd
python -m venv venv
```

### 4. Activate the environment

```cmd
venv\Scripts\activate
```

### 5. Install dependencies

```cmd
python -m pip install -r requirements.txt
```

### 6. Run the application

```cmd
streamlit run app.py
```

The application will be available in your browser.

---

## Limitations and Future Improvements

The current model provides a strong starting point, but several improvements are possible:

- Improve spam recall and reduce false negatives.
- Experiment with alternative classification algorithms.
- Perform hyperparameter tuning.
- Explore more advanced text preprocessing techniques.
- Evaluate the model on newer and more diverse SMS datasets.
- Investigate probability calibration.
- Add automated model testing and monitoring.
- Explore deployment improvements and model versioning.

---

## Disclaimer

This project is an educational machine learning application. Its predictions are not guaranteed to be correct.

A message classified as legitimate may still be fraudulent or harmful. Always exercise caution when interacting with suspicious messages.

---

## Author

**Gedion Fetene**

Computer Science Graduate | Software Engineer | Machine Learning & AI Enthusiast

- GitHub: [@Gedion48](https://github.com/Gedion48)
- Live Project: [SMS Spam Detection](https://smith-spam-detection.streamlit.app/)

*Building practical software and exploring machine learning through hands-on projects.*
