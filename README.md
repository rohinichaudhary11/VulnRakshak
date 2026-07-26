# 🛡️ VulnRakshak

> AI-Powered Web Vulnerability Scanner for Automated Security Assessment

VulnRakshak is a modern web vulnerability scanning platform that helps users identify common security weaknesses in web applications through automated analysis. It provides an intuitive interface, secure authentication, detailed vulnerability reports, and cloud deployment for real-world accessibility.

---

## 🚀 Live Demo
https://vulnrakshak-frontend.onrender.com


### 🌐 Frontend
https://vulnrakshak-frontend.onrender.com

### ⚙️ Backend API
https://vulnrakshak-api.onrender.com

### 📚 API Documentation (Swagger)
https://vulnrakshak-api.onrender.com/docs

---

# 📖 Overview

VulnRakshak is designed to simplify web security testing by providing an easy-to-use platform for scanning websites and managing vulnerability reports.

The project combines a modern frontend with a scalable FastAPI backend, PostgreSQL database, cloud deployment, and secure OTP-based authentication.

---

# ✨ Features

- 🔐 Secure User Authentication
- 📧 OTP Email Verification
- 🔑 JWT Authentication
- 👤 User Account Management
- 📊 Dashboard
- 🌐 Website Vulnerability Scanning
- 📄 Report Generation
- ☁️ Cloud Deployment
- 🔒 Secure Password Hashing
- ⚡ REST API
- 📚 Swagger API Documentation
- 📱 Responsive User Interface

---

# 🏗️ Project Architecture

```
Frontend (HTML + CSS + JavaScript)
            │
            ▼
     FastAPI Backend
            │
            ▼
     Neon PostgreSQL
            │
            ▼
 Authentication & Reports
            │
            ▼
      Email Service (Brevo)
```

---

# 🛠️ Tech Stack

## Frontend

- HTML5
- CSS3
- JavaScript (ES6)

## Backend

- Python
- FastAPI
- Uvicorn

## Database

- PostgreSQL
- Neon Database

## Authentication

- JWT
- OTP Verification
- Password Hashing (bcrypt)

## Email

- Brevo Email API

## Deployment

- Render
- GitHub

---

# 📂 Project Structure

```
VulnRakshak
│
├── frontend
│   ├── assets
│   ├── pages
│   ├── js
│   ├── css
│   └── index.html
│
├── backend
│   ├── routes
│   ├── database
│   ├── middleware
│   ├── scanner
│   ├── services
│   ├── reports
│   ├── utils
│   └── main.py
│
└── README.md
```

---

# 🔒 Authentication Flow

```
User Registration
        │
        ▼
Generate OTP
        │
        ▼
Email Verification
        │
        ▼
Account Activated
        │
        ▼
User Login
        │
        ▼
JWT Token
        │
        ▼
Protected Dashboard
```

---

# ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/DeepakSharma-dadhich/web-vulnerability-scanner.git
```

Go to project directory

```bash
cd web-vulnerability-scanner
```

---

## Backend

Create Virtual Environment

```bash
python -m venv venv
```

Activate Environment

Windows

```bash
venv\Scripts\activate
```

Install Dependencies

```bash
pip install -r requirements.txt
```

Run Backend

```bash
uvicorn backend.main:app --reload
```

---

## Frontend

Open

```
frontend/index.html
```

or use any local web server.

---

# 📸 Screenshots

- Home Page
- Authentication
- Dashboard
- Scanner
- Reports

(Add screenshots here)

---

# 🔐 Security

- Password Hashing
- JWT Authentication
- OTP Verification
- Secure REST APIs
- CORS Protection
- Environment Variables
- SQL Injection Protection
- Input Validation

---

# 📈 Future Enhancements

- AI-based Threat Detection
- Multi-user Workspaces
- Scan Scheduling
- Email Notifications
- CVE Database Integration
- OWASP Top 10 Risk Analysis
- PDF Report Export
- Advanced Dashboard Analytics

---

# 👨‍💻 Author

**Deepak Sharma Dadhich**

GitHub:
https://github.com/DeepakSharma-dadhich

---

# ⭐ Support

If you like this project, consider giving it a ⭐ on GitHub.

---

# 📜 License

This project is developed for educational and academic purposes.
