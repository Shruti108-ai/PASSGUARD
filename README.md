# 🔐 PASSGUARD – Password Security Analyzer

A Python-based cybersecurity application designed to analyze password strength, calculate password entropy, generate secure passwords, and create downloadable PDF security reports.

## 🚀 Features

### 1. Password Strength Analyzer
- Evaluates password strength using zxcvbn.
- Detects commonly used passwords.
- Handles long passwords.
- Identifies password weaknesses.
- Provides security recommendations.

### 2. Password Entropy Calculator
- Estimates password entropy in bits.
- Evaluates password guessability.
- Displays estimated number of guesses.

### 3. Secure Password Generator
- Generates random passwords.
- Customizable password length.
- Uppercase and lowercase letters.
- Numbers and special characters.
- Uses the project's cryptographically secure generation implementation.

### 4. PDF Security Reports
- Generates downloadable PDF reports.
- Includes password analysis results.
- Provides security recommendations.

### 5. Interactive Dashboard
- Built using Streamlit.
- Dark cybersecurity-inspired interface.
- Interactive password analysis and generation.

## 🛠️ Technologies Used

- Python
- Streamlit
- zxcvbn
- ReportLab

## 📁 Project Structure

```text
Password-Strength-Checker/
│
├── app.py
├── password_checker.py
├── password_entropy.py
├── password_generator.py
├── pdf_report.py
│
├── test_checker.py
├── test_entropy.py
├── test_generator.py
├── test_pdf.py
│
├── README.md
└── requirements.txt
```

## ⚙️ Installation

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the project

```bash
cd Password-Strength-Checker
```

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

### Step 4: Activate the environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
pip install streamlit zxcvbn reportlab
```

### Step 6: Run the application

```bash
python -m streamlit run app.py
```

## 🧪 Testing

Run the following commands individually:

```bash
python test_checker.py
python test_entropy.py
python test_generator.py
python test_pdf.py
```

All four test modules have passed during development.

## 🔒 Security Notes

- Use dummy passwords while demonstrating the application.
- Never share real passwords.
- Do not use this application as a substitute for a professional security audit.
- Entropy and password-strength estimates are not guarantees of security.

## 👩‍💻 Project Information

**Project Name:** PASSGUARD – Password Security Analyzer

**Domain:** Cybersecurity

**Language:** Python

**Interface:** Streamlit

**Purpose:** Password strength assessment and secure password generation.

---

*Developed as a cybersecurity project to explore password security, entropy analysis and secure password generation.*