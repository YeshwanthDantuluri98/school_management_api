# School Management API

A simple school management backend built using FastAPI, PostgreSQL, Docker, and AI integration.

This project provides APIs to manage students and teachers. It also includes two AI integration approaches:

1. Direct OpenAI tool-calling approach
2. MCP-based agent approach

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
* OpenAI API
* OpenAI Agents SDK
* MCP
* HTTPX
* Python Dotenv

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

## AI Integration

This project supports two AI approaches.

---

## Approach 1: Direct OpenAI Tool Calling

This approach connects FastAPI directly with OpenAI.

Flow:

User message
→ FastAPI AI route
→ OpenAI model
→ Python tool function
→ PostgreSQL database
→ OpenAI final response
→ User

Endpoint:

POST /ai/direct-chat

This approach is simple and useful when the AI tools are only needed inside this FastAPI project.

Example prompts:

* How many students and teachers are there?
* Show all students in class 10th section A
* Who teaches Mathematics?
* List all teachers

---

## Approach 2: MCP-Based Agent

This approach uses a proper MCP server.

Flow:

User message
→ FastAPI MCP chat route
→ OpenAI Agent
→ MCP Server
→ FastAPI student/teacher APIs
→ PostgreSQL database
→ AI final response
→ User

Endpoint:

POST /ai/mcp-chat

This approach is useful when you want your school management tools to be exposed in a reusable MCP-compatible format.

The MCP server exposes tools such as:

* Get all students
* Get student by ID
* Get all teachers
* Get teacher by ID
* Create student
* Create teacher

MCP tools are registered using the `@mcp.tool()` decorator.

---

## Project Setup

### 1. Create the project folder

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
* openai
* openai-agents
* mcp
* httpx

---

### 4. Create environment file

Create a `.env` file in the root folder of the project.

The `.env` file should contain:

* PostgreSQL database URL
* OpenAI API key

Example environment variables:

DATABASE_URL
OPENAI_API_KEY

Do not push the `.env` file to GitHub.

---

## OpenAI API Key Setup

Create an OpenAI API key from the OpenAI Platform dashboard.

OpenAI recommends keeping API keys secret and loading them through environment variables instead of hardcoding them inside source code. OpenAI also provides key-level permissions such as All, Restricted, and Read Only. Restricted keys allow endpoint-level permissions.

For this project, the OpenAI key needs access to:

* Model capabilities
* Responses API
* List models

If you are using a Restricted key, enable:

* List models → Read
* Model capabilities → Responses → Read

If model access issues continue during development, create a new key with All permissions.

The OpenAI Models API can list the models available to your project. Use this if you get model access errors.

---

## Common OpenAI Errors

### Invalid API Key

If you see:

Incorrect API key provided

It means the API key is invalid, expired, copied incorrectly, or revoked.

Fix:

* Create a fresh API key
* Update the `.env` file
* Restart the FastAPI server

---

### Project Does Not Have Access to Model

If you see:

Project does not have access to model

It means your API key is valid, but your project does not have permission to use that model.

Fix:

* Enable model permissions in the API key settings
* Enable List models permission
* Use a model available in your OpenAI project
* Run a model list check and use one of the returned model IDs

---

### Permission Error with Restricted Key

If you are using a Restricted API key and the model call fails, check the API key permission screen.

For this project, make sure the key has access to the Responses API because the code uses the Responses endpoint.

---

## PostgreSQL Docker Setup

PostgreSQL is started using Docker Compose.

The database container creates:

* Database name: school_db
* Username: school_user
* Password: school_password
* Port: 5432

Once Docker is started, PostgreSQL will be available locally.

---

## Run the Project

### 1. Start PostgreSQL

Start the PostgreSQL Docker container using Docker Compose.

### 2. Run FastAPI

Start the FastAPI server locally using Uvicorn.

The API will run on:

http://127.0.0.1:8000

Swagger API documentation will be available at:

http://127.0.0.1:8000/docs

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

## AI API Endpoints

### Direct OpenAI Tool Calling

Endpoint:

POST /ai/direct-chat

Used for direct OpenAI tool-calling inside the FastAPI app.

Example questions:

* How many students and teachers are there?
* Show all students in class 10th section A
* List all teachers
* Who teaches Mathematics?

---

### MCP Agent

Endpoint:

POST /ai/mcp-chat

Used for MCP-based AI tool calling.

Example questions:

* List all students
* List all teachers
* Create a new student
* Create a new teacher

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

## Database Notes

PostgreSQL is used as the main database.

The application creates the required tables automatically when the FastAPI server starts.

Tables used:

* students
* teachers

During development, if table columns are changed in the models, the database may need to be reset because automatic table creation does not update existing table columns.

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

Open Swagger docs:

http://127.0.0.1:8000/docs

---

## MCP Notes

The MCP server exposes school management actions as tools.

The MCP agent route can automatically start and communicate with the MCP server.

For this project, the MCP server calls the existing FastAPI student and teacher APIs using HTTPX.

This keeps the architecture clean:

FastAPI handles business logic
PostgreSQL stores data
MCP exposes tools
OpenAI Agent decides which tool to call

---

## Git Ignore

The project should ignore:

* .env
* venv
* **pycache**
* Python cache files

Never commit API keys or environment files to GitHub.

---

## Future Improvements

This project can be extended with:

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
* More MCP tools
* AI-based school reports
* AI-based student search
* AI-based teacher analytics

---

## Summary

This project is a complete learning backend for:

* FastAPI
* PostgreSQL
* Docker
* Async SQLAlchemy
* CRUD APIs
* OpenAI direct tool calling
* MCP-based tool calling

It can be used as a base for a larger school management system.
