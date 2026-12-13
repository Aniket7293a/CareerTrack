# íº€ CareerTrack v2.0 â€” Job Application Tracker

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Flask](https://img.shields.io/badge/Flask-Backend-black)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-blue)
![Docker](https://img.shields.io/badge/Docker-Compose-2496ED)

CareerTrack is a full-stack job application tracker designed to help users manage job applications, track interviews and monitor their career progress.

Built as part of my **#90DaysOfDevOps** learning journey.

## âœ¨ Features

- User registration and login
- Job application management
- Interactive dashboard and analytics
- Kanban board and interview calendar
- Profile and skills management
- CSV export and JSON backup
- Persistent PostgreSQL storage
- Dockerized application

## í» ï¸ Tech Stack

| Component | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, Flask |
| Database | PostgreSQL |
| Containerization | Docker |
| Orchestration | Docker Compose |
| Database Management | Adminer (Optional) |

## í¿—ï¸ Project Architecture

![Architecture](images/architecture.png)

## í³¸ Application Screenshots

### Dashboard

![Dashboard](images/dashboard.png)

### Login Page

![Login](images/login.png)

### Sign Up Page

![Sign Up](images/signup.png)

## íº€ Getting Started

### Prerequisites

- Git
- Docker
- Docker Compose

### 1. Clone the repository

```bash
git clone https://github.com/Aniket7293a/CareerTrack.git
cd CareerTrack
```

### 2. Configure environment variables

```bash
cp .env.example .env
```

Generate a secret key:

```bash
docker run --rm python:3.12-slim python -c "import secrets; print(secrets.token_hex(32))"
```

Update `SECRET_KEY` in your `.env` file.

### 3. Build and start the application

```bash
docker compose up -d --build
```

### 4. Access the application

| Service | URL |
|---|---|
| CareerTrack | http://localhost:5000 |
| Health Check | http://localhost:5000/health |
| Adminer (Optional) | http://localhost:8080 |

### 5. Stop the application

```bash
docker compose down
```

Database data is preserved using a Docker named volume.

## í³‚ Project Structure

```text
CareerTrack/
â”œâ”€â”€ images/
â”‚   â”œâ”€â”€ architecture.png
â”‚   â”œâ”€â”€ dashboard.png
â”‚   â”œâ”€â”€ login.png
â”‚   â””â”€â”€ signup.png
â”œâ”€â”€ static/
â”œâ”€â”€ app.py
â”œâ”€â”€ schema.sql
â”œâ”€â”€ requirements.txt
â”œâ”€â”€ Dockerfile
â”œâ”€â”€ docker-compose.yml
â”œâ”€â”€ .dockerignore
â”œâ”€â”€ .gitignore
â”œâ”€â”€ .env.example
â””â”€â”€ README.md
```

## í²¡ DevOps Learning Outcomes

- Dockerizing a full-stack application
- Multi-container orchestration
- Docker networking and service discovery
- Persistent volumes
- Environment variable management
- Container health checks

## í´’ Security

Never commit your `.env` file.
Default database credentials are for local development only.

## í±¨â€í²» Author

**Aniket Amode**

[GitHub](https://github.com/Aniket7293a) |
[LinkedIn](https://www.linkedin.com/in/aniketamode)

---

â­ If you find this project useful, consider giving it a star!

