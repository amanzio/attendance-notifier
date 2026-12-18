[![Python](https://img.shields.io/badge/python-3.12-3776ab?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![uv](https://img.shields.io/badge/uv-261230?logo=uv&logoColor=white)](https://github.com/astral-sh/uv)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![Angular](https://img.shields.io/badge/Angular-DD0031?logo=angular&logoColor=white)](https://angular.dev)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?logo=postgresql&logoColor=white)](https://www.postgresql.org)
[![License](https://img.shields.io/github/license/amanzio/attendance-notifier)](LICENSE)
[![Coverage](https://img.shields.io/codecov/c/github/amanzio/attendance-notifier)](https://codecov.io/gh/amanzio/attendance-notifier)

# Attendance Notifier

> A full-stack application for viewing class schedules and reporting attendance or absences remotely, built with FastAPI, Angular, and PostgreSQL.

---

## Overview

**Attendance Notifier** is a web application that allows students and staff to:

- **View class schedules** in an easy-to-navigate interface
- **Report absences** for specific classes or periods
- **Confirm attendance** remotely or in person
- **Track attendance history** over time

This project was developed as part of the **Builder AI program** at **Technofutur TIC** and serves as a demonstration of modern full-stack development practices.

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| **Backend** | Python 3.12, FastAPI |
| **Frontend** | Angular |
| **Database** | PostgreSQL |
| **Package Manager** | uv |
| **Linting** | Ruff |
| **CI/CD** | Codecov |

---

## Getting Started

### Prerequisites

- Python 3.12+
- Node.js & npm
- PostgreSQL

### Installation

```bash
# Clone the repository
git clone https://github.com/amanzio/attendance-notifier.git
cd attendance-notifier
```

### Backend Setup

```bash
# Install dependencies with uv
uv sync

# Run the development server
uv run fastapi dev
```

### Frontend Setup

```bash
cd frontend
npm install
npm run start
```

### Database

Create a PostgreSQL database and configure the connection string in your \`.env\` file:

```env
DATABASE_URL=postgresql://user:password@localhost:5432/attendance_db
```

---

## Project Structure

```text
attendance-notifier/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── models/
│   │   └── routers/
│   └── pyproject.toml
├── frontend/
│   └── src/
└── README.md
```

---

## API Documentation

Once the backend is running, interactive API docs are available at:

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

---

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Code Quality

This project uses **Ruff** for linting and formatting:

```bash
uv run ruff check .
uv run ruff format .
```

---

## License

This project is licensed under the terms of the license specified in the [LICENSE](LICENSE) file.

---

## Acknowledgments

- Built as part of the **Builder AI bootcamp** at **Technofutur TIC**
