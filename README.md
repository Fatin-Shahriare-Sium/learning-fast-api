# 🚀 Learning FastAPI (PostgreSQL + Alembic)

A structured backend learning project built with FastAPI, PostgreSQL, and Alembic. This repository focuses on understanding real-world backend practices like database management, migrations, and clean architecture.

---

## 🧰 Tech Stack

* **FastAPI** – Modern Python web framework
* **Uvicorn** – ASGI server
* **SQLAlchemy** – ORM for database operations
* **PostgreSQL** – Relational database
* **Alembic** – Database migration tool
* **Python Dotenv** – Environment variable management

---

## 📁 Project Structure

```
learning-fast-api/
│
├── app/
│   ├── main.py          # Entry point
│   ├── database.py      # DB connection & session
│   ├── models/       # SQLAlchemy models
│   ├── routers/         # API routes (modular)
│   └── schemas/         # Pydantic schemas
│
├── alembic/             # Migration folder
├── alembic.ini          # Alembic config
├── requirements.txt
├── .env
└── README.md
```

---

## ⚙️ Setup Guide

### 1. Clone the Repository

```bash
git clone https://github.com/Fatin-Shahriare-Sium/learning-fast-api.git
cd learning-fast-api
```

---

### 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows**

```bash
venv\\Scripts\\activate
```

**Linux / Mac**

```bash
source venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

If requirements.txt is missing:

```bash
pip install fastapi uvicorn sqlalchemy psycopg2-binary alembic python-dotenv
```

---

## 🐘 PostgreSQL Setup

Make sure PostgreSQL is installed and running.

Create a database:

```sql
CREATE DATABASE fastapi_db;
```

---

## 🔐 Environment Variables

Create a `.env` file in root:

```env
DATABASE_URL=postgresql://postgres:password@localhost:5432/fastapi_db
```

---

## 🔌 Database Configuration (app/database.py)

```python
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)

Base = declarative_base()

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

---

## 🚀 Run the Server

```bash
uvicorn app.main:app --reload
```

Open:

* [http://127.0.0.1:8000](http://127.0.0.1:8000)
* [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

# 🔄 Alembic (Database Migrations)

---

## 1. Initialize Alembic

```bash
alembic init alembic
```

---

## 2. Configure Database URL

Edit `alembic.ini`:

```ini
sqlalchemy.url = postgresql://postgres:password@localhost:5432/fastapi_db
```

---

## 3. Connect Models to Alembic

Edit `alembic/env.py`:

```python
from app.database import Base
from app import models

target_metadata = Base.metadata
```

---

## 4. Create Migration

```bash
alembic revision --autogenerate -m "initial migration"
```

---

## 5. Apply Migration

```bash
alembic upgrade head
```

---

## 6. Rollback Migration

```bash
alembic downgrade -1
```

---

## ⚠️ Important Rules

* ❌ Do NOT use `Base.metadata.create_all()` once using Alembic
* ✅ Always use migrations for schema changes
* ✅ Review generated migration files

---

## 🔄 Development Workflow

1. Update models
2. Generate migration
3. Apply migration

```bash
alembic revision --autogenerate -m "update"
alembic upgrade head
```

---

## 🧠 Common Problems

| Issue               | Cause                 | Solution         |
| ------------------- | --------------------- | ---------------- |
| No changes detected | Models not imported   | Import in env.py |
| Tables not created  | Migration not applied | Run upgrade      |
| Errors after change | Using create_all      | Stop using it    |

---

## 🎯 Learning Goals of This Repo

* Understand FastAPI structure
* Learn SQLAlchemy ORM
* Use PostgreSQL in real projects
* Master Alembic migrations
* Build scalable backend architecture

---

## 🚧 Future Improvements

* Authentication (JWT)
* CRUD APIs with validation
* Docker setup
* Deployment (Render / VPS)
* Testing (Pytest)

---

## 🤝 Contribution

This is a personal learning project. Feel free to fork and experiment.

---

## 📌 Final Note

This project is part of a backend learning journey. The goal is not just to make APIs, but to understand how real production systems are built.

Stay consistent. Keep building. 🚀
