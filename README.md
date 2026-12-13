# 🚀 CareerTrack v2.0 — Job Application Tracker

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Flask](https://img.shields.io/badge/Flask-Backend-black)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-blue)
![Docker](https://img.shields.io/badge/Docker-Compose-2496ED)

CareerTrack is a full-stack job application tracker designed to help users manage job applications, track interviews and monitor their career progress.

This project was built as part of my **#90DaysOfDevOps** learning journey.

## ✨ Features

- User registration and login
- Add, edit and delete job applications
- Interactive dashboard and analytics
- Kanban board and interview calendar
- Profile and skills management
- CSV export and JSON backup
- Persistent PostgreSQL storage
- Dockerized application

## 🛠️ Tech Stack

| Component | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, Flask |
| Database | PostgreSQL |
| Containerization | Docker |
| Orchestration | Docker Compose |
| Database Management | Adminer (Optional) |

## 🏗️ Architecture

![Architecture](images/architecture.png)

## 📸 Screenshots

### Dashboard
![Dashboard](images/dashboard.webp)

### Analytics
![Analytics](images/analytics.webp)

## 🚀 Getting Started

### Prerequisites

- Git
- Docker
- Docker Compose

### 1. Clone the repository

```bash
git clone <repository-url>
cd <repository-folder>
```

### 2. Configure environment variables

```bash
cp .env.example .env
```

Generate a secret key:

```bash
docker run --rm python:3.12-slim python -c "import secrets; print(secrets.token_hex(32))"
```

Replace the `SECRET_KEY` value in your `.env` file with the generated key.

### 3. Build and run

```bash
docker compose up -d --build
```

### 4. Access the application

| Service | URL |
|---|---|
| CareerTrack | http://localhost:5000 |
| Health Check | http://localhost:5000/health |
| Adminer (if enabled) | http://localhost:8080 |

### 5. Stop the application

```bash
docker compose down
```

Database data is preserved using a Docker named volume.

## 📂 Project Structure

```text
CareerTrack/
├── static/
├── images/
├── app.py
├── schema.sql
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
├── .gitignore
├── .env.example
└── README.md
```

## 💡 DevOps Learning Outcomes

- Containerizing a full-stack application
- Multi-container orchestration
- Docker networking and service discovery
- Persistent volumes
- Environment variable management
- Container health checks and dependencies

## 🔒 Security Note

Never commit your `.env` file to GitHub.
Default database credentials are for local development only.

## 👨‍💻 Author

**Aniket Amode**

[GitHub](https://github.com/Aniket7293a) |
[LinkedIn](https://www.linkedin.com/in/aniketamode)

---

⭐ If you find this project useful, consider giving it a star!
