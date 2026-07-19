# FlyRank Week 2 - CRUD API

A simple CRUD (Create, Read, Update, Delete) Task API built using FastAPI.

---

## Features

- Create Task
- Get All Tasks
- Get Task by ID
- Update Task
- Delete Task
- Swagger API Documentation
- In-Memory Storage

---

## Tech Stack

- Python
- FastAPI
- Pydantic
- Uvicorn

---

## Installation

Clone the repository

```bash
git clone https://github.com/Sunlight8169/FlyRank-W2-CRUD-API.git
```

Go to project folder

```bash
cd FlyRank-W2-CRUD-API
```

Create Virtual Environment

```bash
python -m venv venv
```

Activate Virtual Environment

Windows

```bash
venv\Scripts\activate
```

Install Dependencies

```bash
pip install -r requirements.txt
```

Run Server

```bash
uvicorn main:app --reload
```

---

## API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | / | Root Endpoint |
| GET | /health | Health Check |
| GET | /tasks | Get All Tasks |
| GET | /tasks/{id} | Get Task by ID |
| POST | /tasks | Create Task |
| PUT | /tasks/{id} | Update Task |
| DELETE | /tasks/{id} | Delete Task |

---

## API Documentation

After running the server, open:

http://127.0.0.1:8000/docs

---

## Project Structure

```
Week2_Build_First_CRUD_API/
│
├── main.py
├── requirements.txt
├── README.md
└── venv/
```

---

## Author

Suraj Vishwakarma