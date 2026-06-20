# School Management API

A simple school management backend built using FastAPI and PostgreSQL.

This project provides APIs to manage students and teachers. The API is built using async FastAPI, async SQLAlchemy, and PostgreSQL. PostgreSQL runs using Docker, while the FastAPI app runs locally using a Python virtual environment.

---

## Tech Stack Used

* Python
* FastAPI
* PostgreSQL
* SQLAlchemy Async
* AsyncPG
* Pydantic
* Uvicorn
* Docker
* Docker Compose
* pgAdmin
* Postman

---

## Features

### Student Management

The student module supports creating, reading, updating, and deleting student records.

Student data includes:

* Name
* Phone number
* Class
* Section
* Gender
* Address
* Date of birth
* Roll number
* Email
* Age

The student ID is generated using UUID.

The roll number is automatically generated based on the student’s class and section.

---

### Teacher Management

The teacher module supports creating, reading, updating, and deleting teacher records.

Teacher data includes:

* Name
* Phone number
* Subject
* Gender
* Email
* Address
* Teacher school ID
* Experience
* Salary
* Qualification
* Age
* Designation

The teacher ID is generated using UUID.

Teacher email and teacher school ID are unique.

---

## Project Setup

### 1. Clone or create the project folder

Create a project folder for the school management API.

Example project folder name:

school_management

---

### 2. Create a virtual environment

Create a Python virtual environment inside the project folder.

For Windows, activate the virtual environment from the Scripts folder.

For Mac or Linux, activate the virtual environment from the bin folder.

---

### 3. Install required packages

Install all required Python packages from the requirements file.

The main packages used are:

* fastapi
* uvicorn
* sqlalchemy
* asyncpg
* pydantic
* python-dotenv
* email-validator

---

### 4. Create environment file

Create a `.env` file in the root folder of the project.

The `.env` file should contain the database connection URL.

The FastAPI app connects to the PostgreSQL database using this environment variable.

---

### 5. Start PostgreSQL using Docker

PostgreSQL is started using Docker Compose.

The database container creates:

* Database name: school_db
* Username: school_user
* Password: school_password
* Port: 5432

Once Docker is started, PostgreSQL will be available locally.

---

### 6. Run the FastAPI application

After PostgreSQL is running, start the FastAPI server locally using Uvicorn.

The API will run on:

http://127.0.0.1:8000

Swagger API documentation will be available at:

http://127.0.0.1:8000/docs

---

## Database

PostgreSQL is used as the main database.

The application creates the required tables automatically when the FastAPI server starts.

Tables used:

* students
* teachers

During development, if table columns are changed in the models, the database may need to be reset because automatic table creation does not update existing table columns.

---

## pgAdmin Connection

pgAdmin can be used to view and manage the PostgreSQL database.

Connection details:

* Host: localhost
* Port: 5432
* Database: school_db
* Username: school_user
* Password: school_password

If localhost does not work, use 127.0.0.1 as the host.

---

## API Testing

APIs can be tested using:

* Swagger UI
* Postman

Swagger UI is available at:

http://127.0.0.1:8000/docs

---

## Student API Endpoints

* Create student
* Get all students
* Get student by ID
* Update student
* Delete student

Student roll numbers are generated automatically.

---

## Teacher API Endpoints

* Create teacher
* Get all teachers
* Get teacher by ID
* Update teacher
* Delete teacher

Teacher email and teacher school ID must be unique.

---

## Useful Commands

Start PostgreSQL Docker container:

docker compose up -d

Stop PostgreSQL Docker container:

docker compose stop

Start existing PostgreSQL container again:

docker compose start

Reset PostgreSQL database during development:

docker compose down -v

Run FastAPI server:

uvicorn app.main:app --reload

Save installed packages:

pip freeze > requirements.txt

---

## Notes

This project is mainly for learning how to build a backend API using FastAPI, PostgreSQL, Docker, and async SQLAlchemy.

For production usage, this project can be extended with:

* Authentication
* Admin login
* Role-based access
* Attendance module
* Fees module
* Exams module
* Marks module
* Timetable module
* Parent login
* Alembic migrations
