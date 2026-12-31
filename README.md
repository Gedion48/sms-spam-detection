\# SMS Spam Detection



A machine learning application that classifies SMS messages as \*\*Spam\*\* or \*\*Ham (Legitimate)\*\* using Natural Language Processing (NLP), TF-IDF feature extraction, and Logistic Regression.



\*\*\[Live Demo](https://smith-spam-detection.streamlit.app/)\*\* · \*\*\[GitHub Repository](https://github.com/Gedion48/sms-spam-detection)\*\*



\---



\## Overview



SMS spam messages are commonly used for unwanted advertising, fraudulent offers, and phishing attempts. This project uses machine learning to identify potentially unwanted messages automatically.



The application takes an SMS message as input, processes its text, and predicts whether it is spam or legitimate. It also displays the model's prediction confidence.



\## Live Application



Try the application here:



\*\*\[Open SMS Spam Detection](https://smith-spam-detection.streamlit.app/)\*\*



Enter a message and see the model's prediction instantly.



\## Model Performance



The model was trained and evaluated using the UCI SMS Spam Collection dataset.



| Metric | Result |

|---|---:|

| Accuracy | 96% |

| Spam Precision | 96% |

| Spam Recall | 75% |

| Spam F1-Score | 84% |



\### Confusion Matrix



| Actual / Predicted | Ham | Spam |

|---|---:|---:|

| Ham | 899 | 4 |

| Spam | 33 | 98 |



\*\*Key observations:\*\*

\- Correctly classified 899 legitimate messages.

\- Correctly identified 98 spam messages.

\- Only 4 legitimate messages were incorrectly classified as spam.

\- Missed 33 actual spam messages.



The model performs well overall, but improving spam recall is an important area for future development.



\## Technologies Used



\- \*\*Python\*\* — Core programming language.

\- \*\*Pandas \& NumPy\*\* — Data manipulation and numerical operations.

\- \*\*Scikit-learn\*\* — Machine learning and model evaluation.

\- \*\*TF-IDF\*\* — Text feature extraction.

\- \*\*Logistic Regression\*\* — Classification algorithm.

\- \*\*Joblib\*\* — Model serialization.

\- \*\*Streamlit\*\* — Interactive web application.



\## Machine Learning Workflow



The project follows a complete machine learning workflow:



1\. \*\*Data Collection:\*\* Loaded the SMS Spam Collection dataset.

2\. \*\*Data Exploration:\*\* Analyzed class distribution, missing values, and duplicate records.

3\. \*\*Data Cleaning:\*\* Removed 403 duplicate records, leaving 5,169 unique messages.

4\. \*\*Data Splitting:\*\* Divided the dataset into 80% training data and 20% testing data, using stratified sampling.

5\. \*\*Feature Extraction:\*\* Converted SMS text into numerical TF-IDF features.

6\. \*\*Model Training:\*\* Trained a Logistic Regression classifier.

7\. \*\*Model Evaluation:\*\* Evaluated performance using accuracy, precision, recall, F1-score, and a confusion matrix.

8\. \*\*Model Saving:\*\* Saved the trained pipeline using Joblib.

9\. \*\*Deployment:\*\* Built and deployed an interactive Streamlit application.



\## Project Structure



```text

sms-spam-detection/

│

├── data/

│   └── SMSSpamCollection

│

├── notebooks/

│   └── 01\_data\_exploration.ipynb

│

├── models/

│   └── spam\_detector.pkl

│

├── app.py

├── requirements.txt

├── .gitignore

└── README.md

```



\## Run Locally



\### 1. Clone the repository



```cmd

git clone https://github.com/Gedion48/sms-spam-detection.git

```



\### 2. Navigate into the project



```cmd

cd sms-spam-detection

```



\### 3. Create a virtual environment



```cmd

python -m venv venv

```



\### 4. Activate the environment



```cmd

venv\\Scripts\\activate

```



\### 5. Install dependencies



```cmd

pip install -r requirements.txt

```



\### 6. Run the application



```cmd

streamlit run app.py

```



The application will open in your browser.



\## Dataset



This project uses the \*\*SMS Spam Collection Dataset\*\*, containing SMS messages labeled as either spam or ham.



\- Original dataset: \[UCI Machine Learning Repository — SMS Spam Collection](https://archive.ics.uci.edu/dataset/228/sms+spam+collection)

\- Original records: 5,572

\- Records after duplicate removal: 5,169

\- Legitimate messages (Ham): 4,516

\- Spam messages: 653



\## Limitations \& Future Improvements



Although the model achieves 96% accuracy, there is room for improvement.



Potential improvements include:



\- Improve spam recall to reduce missed spam messages.

\- Experiment with alternative classification algorithms.

\- Perform hyperparameter tuning.

\- Explore additional text preprocessing techniques.

\- Evaluate the model on newer and more diverse SMS datasets.

\- Investigate probability calibration for more reliable confidence estimates.



\## Disclaimer



This application is an educational machine learning project. Predictions are not guaranteed to be correct. A message classified as legitimate may still be fraudulent or harmful. Always exercise caution when interacting with suspicious messages.



\---



\*\*Built by \[Gedion Fetene](https://github.com/Gedion48)\*\*



\*Exploring Machine Learning and building practical AI applications.\*

