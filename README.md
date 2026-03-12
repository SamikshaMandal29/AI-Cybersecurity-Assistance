# 🛡️ AI Cybersecurity Assistant

The **AI Cybersecurity Assistant** is a Python-based project that demonstrates how artificial intelligence can be applied to detect, analyze, and respond to cybersecurity threats. It combines anomaly detection, phishing email classification, and incident response into a unified dashboard for monitoring and action.

---

## 🚀 Features
- **Anomaly Detection**  
  Detects unusual patterns in network traffic logs (`network_logs.csv`) such as abnormal packet sizes or suspicious IP activity.

- **Phishing Detection**  
  Classifies emails (`emails.csv`) as *safe* or *phishing* using machine learning models.

- **Incident Response Simulation**  
  Simulates actions like blocking IP addresses or isolating endpoints when threats are detected.

- **Web Dashboard (Flask)**  
  A user-friendly interface to visualize alerts, run detection, and trigger incident response actions.

---

## 🛠️ Tech Stack
- **Python 3.10+**
- **Flask** (web framework)
- **Pandas** (data handling)
- **Scikit-learn** (machine learning)
- **Git** (version control)

---

## 📂 Project Structure
AI-Cybersecurity-Assistant/   ← Root project folder
│
├── data/                     ← Folder (for datasets)
│   ├── network_logs.csv       ← File (CSV dataset)
│   ├── emails.csv             ← File (CSV dataset)
│
├── models/                   ← Folder (for ML models)
│   ├── anomaly_detection.py   ← File (Python script)
│   ├── phishing_detection.py  ← File (Python script)
│
├── incident_response/         ← Folder (for response actions)
│   └── response.py            ← File (Python script)
│
├── dashboard/                 ← Folder (for Flask app)
│   ├── app.py                 ← File (Python script)
│   └── templates/             ← Folder (for HTML templates)
│       └── dashboard.html     ← File (HTML page)
│
├── main.py                    ← File (Python entry point)
└── requirements.txt           ← File (dependencies list)




---

## ⚙️ Installation & Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/SamikshaMandal29/AI-Cybersecurity-Assistance.git
   cd AI-Cybersecurity-Assistance

2. **Create a virtual environment**
  python -m venv venv
venv\Scripts\activate   # Windows
source venv/bin/activate # Mac/Linux
Here’s a polished README.md you can use for your GitHub repository. It explains your project clearly, includes setup instructions, and looks professional:

# 🛡️ AI Cybersecurity Assistant

The **AI Cybersecurity Assistant** is a Python-based project that demonstrates how artificial intelligence can be applied to detect, analyze, and respond to cybersecurity threats. It combines anomaly detection, phishing email classification, and incident response into a unified dashboard for monitoring and action.

---

## 🚀 Features
- **Anomaly Detection**  
  Detects unusual patterns in network traffic logs (`network_logs.csv`) such as abnormal packet sizes or suspicious IP activity.

- **Phishing Detection**  
  Classifies emails (`emails.csv`) as *safe* or *phishing* using machine learning models.

- **Incident Response Simulation**  
  Simulates actions like blocking IP addresses or isolating endpoints when threats are detected.

- **Web Dashboard (Flask)**  
  A user-friendly interface to visualize alerts, run detection, and trigger incident response actions.

---

## 🛠️ Tech Stack
- **Python 3.10+**
- **Flask** (web framework)
- **Pandas** (data handling)
- **Scikit-learn** (machine learning)
- **Git** (version control)

---

## 📂 Project Structure


AI-Cybersecurity-Assistant/ │ ├── main.py                # Entry point for detection scripts ├── requirements.txt       # Dependencies ├── data/                  # Sample datasets │   ├── network_logs.csv │   └── emails.csv ├── models/                # ML models ├── incident_response/     # Response scripts └── dashboard/             # Flask app ├── app.py └── templates/ └── dashboard.html

---

## ⚙️ Installation & Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/SamikshaMandal29/AI-Cybersecurity-Assistance.git
   cd AI-Cybersecurity-Assistance

2. **Create a virtual environment**
python -m venv venv
venv\Scripts\activate   # Windows
source venv/bin/activate # Mac/Linux
3. **Install dependencies**
pip install -r requirements.txt
4. **Run detection scripts**
python main.py
5. **Start the dashboard**
cd dashboard
python app.py


- Open your browser at: http://127.0.0.1:5000

📊 Usage
- Upload or edit datasets in data/.
- Run main.py to test anomaly and phishing detection.

🎯 Purpose
This project is intended as a learning and demonstration tool for cybersecurity concepts. It shows how AI can be applied to detect threats and automate responses, while providing a clear, modular codebase for students and developers to build upon.

🤝 Contributing
Pull requests are welcome! For major changes, please open an issue first to discuss what you’d like to change.

📜 License
This project is licensed under the MIT License.
