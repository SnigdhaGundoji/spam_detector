# 📩 Spam Detector using Machine Learning

A machine learning-based SMS Spam Detection system built using Python, NLTK, TF-IDF Vectorization, and Multinomial Naive Bayes.

## 🚀 Features

- Detects whether an SMS/message is **Spam** or **Ham (Not Spam)**
- Text preprocessing using NLTK
- Feature extraction using TF-IDF Vectorizer
- Classification using Multinomial Naive Bayes
- Saves trained model using Joblib
- Command-line prediction interface

---

## 🛠️ Technologies Used

- Python
- Pandas
- NLTK
- Scikit-learn
- Joblib

---

## 📂 Project Structure

```text
SPAM_DETECTOR/
│
├── dataset/
│   └── spam.csv
│
├── src/
│   ├── train.py
│   ├── predict.py
│   ├── preprocess.py
│   ├── spam_model.pkl
│   └── vectorizer.pkl
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/spam-detector-ml.git
cd spam-detector-ml
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🏋️ Train the Model

```bash
cd src
python train.py
```

Output:

```text
Model trained and saved.
```

---

## 🔍 Predict Messages

```bash
python predict.py
```

Example:

```text
Enter message: Congratulations! You have won ₹50,000. Click here to claim now!
Prediction: spam
```

Another example:

```text
Enter message: Hi, are we meeting tomorrow for class?
Prediction: ham
```

---

## 🧠 Machine Learning Pipeline

```text
Input Message
     ↓
Text Preprocessing
     ↓
TF-IDF Vectorization
     ↓
Multinomial Naive Bayes
     ↓
Spam / Ham Prediction
```

---

## 📈 Future Improvements

- Add prediction confidence score
- Build a Streamlit web interface
- Deploy the model online
- Compare multiple ML algorithms
- Add model evaluation metrics

---

## 👩‍💻 Author

Developed by **Snigdha** as a machine learning and NLP project.
