<div align="center">

# 🛡️ VulnRakshak
### AI-powered web vulnerability scanning for faster, clearer security assessment.

[![Python 3.11+](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/) [![FastAPI 0.139](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/) [![Uvicorn 0.51](https://img.shields.io/badge/Uvicorn-4051B5?style=flat-square)](https://www.uvicorn.org/) [![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=111111)](https://developer.mozilla.org/en-US/docs/Web/JavaScript) [![JWT](https://img.shields.io/badge/JWT-000000?style=flat-square&logo=jsonwebtokens&logoColor=white)](https://jwt.io/) [![Render](https://img.shields.io/badge/Render-46E3B7?style=flat-square&logo=render&logoColor=111111)](https://render.com/)

VulnRakshak helps teams identify common web application weaknesses through automated scanning, secure authentication, actionable reports, and a simple dashboard.

🌐 **Live application:** [Frontend](https://vulnrakshak-frontend.onrender.com) · [Backend API](https://vulnrakshak-api.onrender.com) · [Swagger docs](https://vulnrakshak-api.onrender.com/docs)

**[Features](#-features) · [Architecture](#️-project-architecture) · [Tech Stack](#️-tech-stack) · [Installation](#️-installation) · [Security](#-security) · [Documentation](#-documentation)**

* * *

</div>

## 📖 Overview

VulnRakshak is a web security testing platform designed to make vulnerability scanning easier to run and easier to understand. It combines a lightweight frontend with a FastAPI backend, PostgreSQL storage, cloud deployment, and secure OTP-based authentication.

## ✨ Features

- 🔐 Secure user authentication
- 📧 OTP email verification
- 🔑 JWT-based sessions
- 👤 User account management
- 📊 Security dashboard
- 🌐 Website vulnerability scanning
- 📄 Vulnerability report generation
- ☁️ Cloud deployment through Render
- 🔒 Password hashing with bcrypt
- ⚡ REST API access
- 📚 Swagger API documentation
- 📱 Responsive user interface

---

## 🏗️ Project Architecture

```text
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

## 🛠️ Tech Stack

| Domain | Technologies Used |
| --- | --- |
| Frontend | HTML5, CSS3, JavaScript (ES6) |
| Backend API | Python, FastAPI 0.139, Uvicorn 0.51 |
| Database | PostgreSQL, Neon Database, SQLAlchemy |
| Authentication | JWT, OTP verification, bcrypt, python-jose |
| Email | Brevo Email API |
| Deployment | Render, GitHub |

---

## 📂 Project Structure

```text
VulnRakshak/
├── frontend/
│   ├── assets/
│   ├── pages/
│   ├── js/
│   ├── css/
│   └── index.html
├── backend/
│   ├── routes/
│   ├── database/
│   ├── middleware/
│   ├── scanner/
│   ├── services/
│   ├── reports/
│   ├── utils/
│   └── main.py
├── requirements.txt
├── run.py
├── test_collectors.py
└── README.md
```

---

## 🔒 Authentication Flow

```text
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

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/rohinichaudhary11/VulnRakshak.git
cd VulnRakshak
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the backend

```bash
uvicorn backend.main:app --reload
```

### 5. Open the frontend

Open `frontend/index.html` directly or serve the `frontend/` directory with a local web server.

---

## 📸 Screenshots

Planned product views include the home page, authentication screens, dashboard, scanner, and vulnerability reports.

---

## 🔐 Security

- Password hashing
- JWT authentication
- OTP verification
- Secure REST APIs
- CORS protection
- Environment-based secrets
- SQL injection protection
- Input validation

---

## 📈 Future Enhancements

- AI-based threat detection
- Multi-user workspaces
- Scan scheduling
- Email notifications
- CVE database integration
- OWASP Top 10 risk analysis
- PDF report export
- Advanced dashboard analytics

---

## ⭐ Support

If VulnRakshak is useful to you, consider giving the repository a star and sharing feedback through GitHub Issues.

---

## 📚 Documentation

- [Live frontend](https://vulnrakshak-frontend.onrender.com)
- [Backend API](https://vulnrakshak-api.onrender.com)
- [Swagger API documentation](https://vulnrakshak-api.onrender.com/docs)
- [Dependency reference](requirements.txt)

---

## 🤝 Contributing

Contributions and suggestions are welcome. Fork the repository, create a feature branch, make focused changes, and open a pull request with a clear description. Please do not commit credentials, API keys, database URLs, or private scan results.

Before submitting a change, run the available tests and verify that authentication, scanning, reporting, and input validation continue to work as expected.

---

## 📜 License

This project is developed for educational and academic purposes. No separate open-source license file is currently included.
