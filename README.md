# 🔐 PASSGUARD – Personal Cybersecurity Platform

**PASSGUARD** is a personal cybersecurity platform designed to help users improve their digital security through password analysis, secure password generation, encrypted credential storage, AI-powered assistance, and cybersecurity awareness.

The platform combines a modern React frontend with a Python FastAPI backend to provide an interactive security experience.

## 🚀 Features

### 1. Password Security Analyzer
- Evaluates password strength.
- Identifies common and weak passwords.
- Analyzes password characteristics.
- Provides security recommendations.

### 2. Secure Password Generator
- Generates random passwords.
- Customizable password length.
- Configurable uppercase and lowercase letters.
- Optional numbers and special characters.
- Uses cryptographically secure random generation.

### 3. Encrypted Credential Vault
- Securely stores account credentials.
- Master-password-based vault access.
- Supports adding, viewing, editing, and deleting saved credentials.
- Uses encryption to protect stored information.

### 4. Security Reports
- Generates downloadable PDF security reports.
- Presents password analysis results.
- Includes security recommendations.

### 5. PASSGUARD AI Assistant
- AI-powered cybersecurity assistance.
- Helps users understand common security concepts.
- Provides guidance on improving digital security.

### 6. Security Center
Includes educational content on:
- Password Security
- Multi-Factor Authentication (MFA)
- Safe Browsing
- Phishing Awareness
- Cloud Security
- Security Updates

## 🛠️ Technology Stack

**Frontend**
- React.js
- Vite
- JavaScript
- CSS

**Backend**
- Python
- FastAPI
- Uvicorn

**Security and Other Libraries**
- zxcvbn
- Cryptography
- ReportLab
- Google Gemini API

## 🏗️ Project Architecture

```text
PASSGUARD/
│
├── backend/
│   └── main.py
│
├── frontend/
│   ├── public/
│   └── src/
│       ├── App.jsx
│       ├── App.css
│       ├── index.css
│       ├── main.jsx
│       └── pages/
│           └── ModulePages.jsx
│
├── assets/
├── pages/
├── app.py
├── password_checker.py
├── password_entropy.py
├── password_generator.py
├── password_report.py
├── pdf_report.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### Prerequisites
- Python
- Node.js and npm
- Git

### Step 1: Clone the repository

```bash
git clone https://github.com/Shruti108-ai/PASSGUARD.git
```

### Step 2: Navigate to the project directory

```bash
cd PASSGUARD
```

### Step 3: Set up the Python environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 4: Install backend dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Install frontend dependencies

```bash
cd frontend
npm install
```

### Step 6: Start the frontend

```bash
npm run dev
```

### Step 7: Start the backend

Open another terminal at the project root, activate the virtual environment, and run:

```bash
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8001
```

The frontend development server and backend API can now run locally.

## 🧪 Testing

The repository includes Python test modules covering password analysis, entropy, password generation, PDF reporting, and vault functionality.

Run individual test modules using:

```bash
python test_checker.py
python test_entropy.py
python test_generator.py
python test_pdf.py
```

## 🔒 Security Considerations

- Never use real passwords for demonstrations or testing.
- Never commit API keys, environment files, or personal credentials.
- Keep master passwords private.
- Use strong, unique passwords for online accounts.
- Password strength estimates do not guarantee protection against every attack.
- Review security configurations before deploying the application publicly.

## 👩‍💻 Project Information

| Attribute | Details |
|---|---|
| Project | PASSGUARD |
| Domain | Cybersecurity |
| Frontend | React.js |
| Backend | Python FastAPI |
| Database/Storage | Local encrypted vault storage |
| AI Integration | Google Gemini |
| Repository | [GitHub – PASSGUARD](https://github.com/Shruti108-ai/PASSGUARD) |

---

*PASSGUARD is developed as a cybersecurity project exploring password security, secure credential management, encryption, and cybersecurity awareness.*