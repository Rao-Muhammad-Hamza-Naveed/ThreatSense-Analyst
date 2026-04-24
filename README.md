# 🛡️ ThreatSense Analyst: AI-Powered Cyber Defense Engine

**ThreatSense Analyst** is an enterprise-grade Security Operations Center (SOC) dashboard. It leverages Large Language Models (LLMs) to automate the analysis of raw security logs and provide instantaneous auto-remediation strategies for modern cybersecurity infrastructures.

---

## 👤 Developer Profile
* **Name:** Rao Muhammad Hamza Naveed
* **University:** University of Engineering & Technology (UET) Taxila
* **Registration Number:** 24-CS-159
* **Role:** Cybersecurity Researcher & AI Innovations Specialist

---

## ✨ Key Features
* **🎬 Cinematic Splash Screen:** A custom-built, 5-second loading sequence for secure system initialization.
* **⚡ Live Attack Monitor:** Intercepts and analyzes simulated real-time threats like SQL Injection and unauthorized access attempts.
* **📡 Manual Log Ingestion:** Allows analysts to paste raw logs from WAFs or system kernels for deep AI forensic analysis.
* **🧩 AI Auto-Remediation:** Generates critical risk assessments and provides the exact code fixes to patch vulnerabilities instantly.
* **🛰️ Global Telemetry:** A sophisticated UI featuring live network "X-Ray" scanning and global node status monitoring.
* **📋 Forensic Auditing:** One-click security audit generation, locally logged and tagged with system admin credentials.

---

## 🚀 Tech Stack
* **Language:** Python 3.14
* **Frontend:** Streamlit (Customized with Matrix-themed CSS/JavaScript)
* **AI Engine:** Google Gemini 2.5 Flash
* **Security:** Base64-encoded asset delivery & Environment Variable Isolation

---

## 🛠️ Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/Rao-Muhammad-Hamza-Naveed/ThreatSense-Analyst.git(https://github.com/Rao-Muhammad-Hamza-Naveed/ThreatSense-Analyst.git)
cd ThreatSense-Analyst

### 2. Configure Environment
Create a folder named .streamlit and a file inside it named secrets.toml to store your API key securely:

Ini, TOML
GEMINI_API_KEY = "your_api_key_here"

### 3. Install Dependencies
Bash
pip install streamlit google-genai python-dotenv

### 4. Run the Dashboard
Bash
streamlit run app.py

🛡️ Security Note
This project utilizes a .gitignore file to ensure that sensitive API keys and virtual environment files are never exposed to the public repository, following industry-standard security practices.



