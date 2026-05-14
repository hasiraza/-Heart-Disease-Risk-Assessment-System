# 🫀 Heart Disease Risk Assessment System

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-RandomForest-green)
![Framework](https://img.shields.io/badge/API-FastAPI-red)
![Status](https://img.shields.io/badge/Status-Active-success)

---

## 📌 Project Overview

The **Heart Disease Risk Assessment System** is a Machine Learning-based application that predicts whether a patient is **Healthy** or **At Risk** based on medical parameters.

It uses a trained **Random Forest Classifier** and provides:
- ⚡ Real-time predictions
- 📊 Probability score (confidence)
- 🧠 Intelligent preprocessing pipeline
- 🌐 REST API using FastAPI
- 🖥️ Simple GUI using Tkinter

---

## 🚀 Features

- Predict heart disease risk instantly
- Handles missing and extra user inputs safely
- Returns:
  - Prediction: `Healthy` / `At Risk`
  - Probability score
- RESTful API support
- Simple desktop GUI interface
- Scalable ML pipeline

---

## 🏗️ Project Structure


project/
│── main.py
│── model.pkl
│── features.pkl
│── requirements.txt
│── README.md


---

## 🧠 Machine Learning Model

- Algorithm: Random Forest Classifier
- Library: scikit-learn
- Type: Supervised Learning (Classification)
- Output:
  - 0 → Healthy
  - 1 → At Risk

---

## ⚙️ Installation

### 1️⃣ Clone Repository
```bash
git clone https://github.com/your-username/heart-disease-system.git
cd heart-disease-system
2️⃣ Create Virtual Environment
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows
3️⃣ Install Dependencies
pip install -r requirements.txt
▶️ Run API (FastAPI)
python -m uvicorn main:app --reload

Open browser:

http://127.0.0.1:8000/docs
🖥️ Run GUI Application
python main.py
📩 API Usage Example
Request
{
  "age": 55,
  "cholesterol": 240,
  "blood_pressure": 140,
  "chest_pain_type_4": 1
}
Response
{
  "prediction": "At Risk",
  "probability": 0.87
}
📊 Model Workflow
Data Collection → Preprocessing → Feature Engineering → Model Training → Prediction API → GUI Interface
🧩 Technologies Used
Python 🐍
scikit-learn 🤖
Pandas 📊
FastAPI ⚡
Uvicorn 🚀
Tkinter 🖥️
Joblib 💾
📈 Future Improvements
🔐 Authentication system
📊 SHAP explainable AI integration
☁️ Cloud deployment (AWS / Render)
🏥 Medical report PDF generator
📱 Mobile app version
👨‍💻 Author

Muhammad Haseeb

📜 License

This project is licensed under the MIT License.

⭐ Support

If you like this project, give it a ⭐ on GitHub!


---

## 🚀 If you want next upgrade

I can also help you:

- :contentReference[oaicite:0]{index=0}
- :contentReference[oaicite:1]{index=1}
- :contentReference[oaicite:2]{index=2}
- :contentReference[oaicite:3]{index=3}

Just tell 👍