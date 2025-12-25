# To-Do App Backend

This project is a backend API for managing a To-Do list, developed as Software Engineering Exercise 1.

## Tech Stack
- Python
- FastAPI
- SQLAlchemy
- SQLite
- Docker & Docker Compose

## Features
- Create Todo
- Read All Todos
- Read Single Todo
- Update Todo
- Delete Todo

## Run Project

Make sure Docker is installed, then run:

docker compose up --build

## API Documentation (Swagger)
http://localhost:8000/docs

## Project Structure
.
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   ├── database.py
│   └── routes.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
