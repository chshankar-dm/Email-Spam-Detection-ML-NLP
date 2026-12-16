# 📧 Intelligent Email Spam Detection System

### An Intelligent Email Spam Detection System Using Machine Learning and Natural Language Processing

## 📌 Project Overview

The Intelligent Email Spam Detection System is a machine learning-based application designed to identify and classify emails as **Spam** or **Not Spam (Ham)**.

The project uses Natural Language Processing (NLP) techniques and machine learning algorithms to process email text and predict whether an email is unwanted or legitimate.

The application provides an interactive interface built using Streamlit, allowing users to enter email content and view classification results.

## 🎯 Project Objectives

- Detect unwanted and spam emails automatically.
- Apply machine learning techniques to email classification.
- Perform text preprocessing using NLP.
- Build an interactive and user-friendly web application.
- Demonstrate the practical use of machine learning in email security.

## ✨ Key Features

- Email spam and ham classification.
- Text preprocessing and cleaning.
- Natural Language Processing integration.
- Machine learning-based prediction.
- Interactive Streamlit user interface.
- Data preparation and processing pipeline.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Scikit-learn | Machine learning |
| NLTK | Natural Language Processing |
| spaCy | NLP processing |

## 📂 Project Structure

```text
EmailSpam/
│
├── main.py
├── ML.py
├── DP.py
├── prepare_data.py
├── raw_dataset.csv
├── Cleaned_Data.csv
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/chshankar-dm/Email-Spam-Detection-ML-NLP.git
```

### 2. Navigate to the project directory

```bash
cd Email-Spam-Detection-ML-NLP
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install the required packages

```bash
pip install -r requirements.txt
```

### 6. Download the required NLP resources

```bash
python -m spacy download en_core_web_sm
```

```bash
python -m nltk.downloader stopwords punkt punkt_tab
```

### 7. Run the application

```bash
streamlit run main.py
```

The application should open in your browser.

## 🚀 How to Use

1. Start the Streamlit application.
2. Open the application in your browser.
3. Enter or provide the email text.
4. Submit the email for classification.
5. View the prediction result.

## 📊 Dataset

The project includes a raw email dataset named `raw_dataset.csv`, which is used for data preparation and processing.

## 🔮 Future Enhancements

- Improve classification accuracy.
- Integrate additional machine learning models.
- Support real-time email analysis.
- Enhance the user interface and visualization.
- Explore deployment through cloud platforms.

## 👨‍💻 Author

**Project:** Intelligent Email Spam Detection System

**GitHub Repository:**  
https://github.com/chshankar-dm/Email-Spam-Detection-ML-NLP


## Application Screenshots

### 1. Application Home Page
![Home Page](screenshots/01_home_page.png)

### 2. Sample Email
![Sample Email](screenshots/02_sample_email_in_gmail.png)

### 3. Non-Spam Prediction
![Non-Spam Prediction](screenshots/03_non_spam_prediction.png)

### 4. Named Entity Recognition - Non-Spam
![NER Non-Spam](screenshots/04_named_entity_recognition_non_spam.png)

### 5. Another Sample Email
![Another Sample Email](screenshots/05_another_sample_email_in_gmail.png)

### 6. Spam Prediction
![Spam Prediction](screenshots/06_spam_prediction.png)

### 7. Named Entity Recognition - Spam
![NER Spam](screenshots/07_named_entity_recognition_spam.png)

# My Project

## 🚀 Live Demo

Try my deployed application here:

[Click Here to Open My Project]((https://email-spam-detection-ml-nlp-3bp5yva8qrs86z584u3eug.streamlit.app/))

## 💻 Technologies Used
- Python
- Streamlit
- Pandas
- NumPy

## ⚙️ How to Run Locally

1. Clone this repository:
   ```bash
   git clone [(https://github.com/chshankar-dm/Email-Spam-Detection-ML-NLP)]
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the application:
   ```bash
   streamlit run app.py
   ```



# My Project

## 🚀 Live Demo

Try my deployed application here:

[Click Here to Open My Project](https://email-spam-detection-ml-nlp-3bp5yva8qrs86z584u3eug.streamlit.app/)

## 💻 Technologies Used
- Python
- Streamlit
- Pandas
- NumPy

## ⚙️ How to Run Locally

1. Clone this repository:
   ```bash
   git clone https://github.com/chshankar-dm/Email-Spam-Detection-ML-NLP
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the application:
   ```bash
   streamlit run app.py
   ```



