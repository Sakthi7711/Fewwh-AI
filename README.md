# Fewwh AI – Personal AI Agent

> Building a personal AI agent from scratch, one step at a time.

## 1. Project Vision

Fewwh is a personal AI agent designed to help people manage their everyday lives.

The goal is to build an AI assistant that goes beyond answering questions. It should understand user needs, remember important information, organise tasks and eventually perform useful actions independently.

This project is being developed step by step while learning Python, Generative AI, LLMs, AI agents and database management.

### Technologies

- Python
- Google Gemini API
- PostgreSQL
- SQL
- python-dotenv
- Git and GitHub

---

# 2. Project Setup

## Step 1: Creating the project

We started by creating a project directory named `fewwwh`.

### Project structure

```text
fewwwh/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── agent.py
│   ├── config.py
│   └── database.py
│
├── memory/
├── tools/
├── venv/
│
├── .env
├── .gitignore
└── requirements.txt
```

### What we learned

- How to organise a Python project.
- Why we separate application logic into different files.
- What Python packages are.
- Why project structure matters as applications grow.

## Step 2: Creating a virtual environment

Command:

```powershell
python -m venv venv
```

Activating the environment:

```powershell
.\venv\Scripts\Activate.ps1
```

### What is a virtual environment?

A virtual environment creates an isolated Python environment for a particular project.

It allows us to install dependencies without affecting other Python projects on the computer.

## Step 3: Installing dependencies

Command:

```powershell
pip install google-genai python-dotenv psycopg[binary]
```

Saving dependencies:

```powershell
pip freeze > requirements.txt
```

Installing dependencies later:

```powershell
pip install -r requirements.txt
```

### What we learned

- Installing Python packages using pip.
- Managing project dependencies.
- Using requirements.txt to reproduce the development environment.

---

# 3. Environment Variables and API Security

## Step 4: Creating the .env file

We created a `.env` file in the project root.

```env
GEMINI_API_KEY=your_api_key_here
DB_HOST=localhost
DB_PORT=5432
DB_NAME=Fewwh_db
DB_USER=postgres
DB_PASSWORD=your_database_password
```

Never upload actual API keys or database passwords to GitHub.

## Step 5: Understanding .gitignore

We created a `.gitignore` file.

```gitignore
.env
venv/
__pycache__/
*.py[cod]
.DS_Store
```

### What we learned

- What environment variables are.
- Why API keys must remain private.
- How Python reads environment variables.
- How Git ignores files and folders.

---

# 4. Gemini API Integration

## Step 6: Understanding the Gemini API

We wanted Fewwh to communicate with a Large Language Model.

A Large Language Model (LLM) is an AI model trained to understand and generate human language.

We used Google's Gemini API to connect our Python application to a Gemini model.

### Basic concept

```text
User Input
    |
    v
Python Application
    |
    v
Gemini API
    |
    v
Gemini Model
    |
    v
Generated Response
    |
    v
User
```

## Step 7: First Gemini connection

The basic idea was to send a message to Gemini and receive its response.

```python
from google import genai

client = genai.Client(api_key="YOUR_API_KEY")

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Hello, who are you?"
)

print(response.text)
```

**What we learned:**

- Creating an API client.
- Sending prompts to an LLM.
- Understanding model names.
- Receiving generated text.
- Understanding API requests and responses.

## Step 8: Improving API security

Instead of writing the API key directly inside Python code, we moved it into `.env`.

Our `config.py` handles configuration.

```python
import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
```

### Explanation

`load_dotenv()` loads variables from the `.env` file.

`os.getenv()` retrieves the requested environment variable.

This makes the application more secure and easier to configure.

---

# 5. Building the First Conversational Assistant

## Step 9: Creating agent.py

Initially, we needed a function that could accept a user message and return an AI-generated response.

```python
from google import genai
from app.config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

def get_response(user_message):

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=user_message
    )

    return response.text
```

### What we learned

- Creating reusable functions.
- Passing arguments to functions.
- Returning values.
- Separating AI logic from the main application.
- Connecting Python with an LLM.

## Step 10: Creating main.py

We needed a way for users to interact with Fewwh through the terminal.

```python
from app.agent import get_response

def main():

    print("==============================")
    print("          FEWWH AI")
    print("   Your Personal AI Assistant")
    print("==============================")

    while True:

        user_message = input("\nYou: ")

        if user_message.lower() == "exit":
            print("Fewwh: Goodbye!")
            break

        response = get_response(user_message)

        print(f"\nFewwh: {response}")


if __name__ == "__main__":
    main()
```

### What we learned

- Taking user input using `input()`.
- Using while loops.
- Using conditional statements.
- Calling functions from other Python files.
- Understanding the `__name__ == "__main__"` condition.
- Building a basic command-line application.

## Step 11: Running the application

Command:

```powershell
python -m app.main
```

Example interaction:

```text
==============================
          FEWWH AI
   Your Personal AI Assistant
==============================

You: who are you?

Fewwh: I'm Fewwh, your personal AI assistant!

You: exit

Fewwh: Goodbye!
```

At this point, we had successfully built our first working AI assistant.

---

# 6. Improving Fewwh's Responses

## Step 12: Giving Fewwh a personality

We wanted Fewwh to behave like a personal life-management assistant rather than a generic chatbot.

We introduced instructions describing its role and purpose.

Example:

```python
SYSTEM_INSTRUCTION = """
You are Fewwh, a personal AI assistant.

Your purpose is to help users manage their everyday lives.

You should:

1. Understand the user's needs.
2. Help organise tasks.
3. Suggest practical solutions.
4. Help users prioritise their responsibilities.
5. Communicate naturally and clearly.

Be supportive, practical and concise.
"""
```

### What we learned

- What system instructions are.
- How prompts influence LLM responses.
- The difference between a generic chatbot and a specialised assistant.
- How to define an AI assistant's role.

---

# 7. Understanding API Errors

During development, we encountered API errors.

### Error 1: 503 UNAVAILABLE

The model was temporarily unavailable because of high demand.

What we learned:

- API services can experience temporary failures.
- An application should eventually handle errors gracefully.
- We should not assume every API request succeeds.

### Error 2: 404 NOT_FOUND

The selected model was no longer available to new users.

We inspected the available models using the Gemini API and selected a supported model.

Example model-listing code:

```python
from google import genai
from app.config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

for model in client.models.list():
    print(model.name)
```

### What we learned

- How to inspect available models.
- Why model names matter.
- How to troubleshoot API errors.
- Why applications should be designed to handle changing external services.

---

# 8. PostgreSQL Integration

## Step 13: Why we needed a database

Until this stage, Fewwh could communicate with the user, but it did not have a proper persistent database for storing user information.

We decided to use PostgreSQL.

### What is PostgreSQL?

PostgreSQL is a relational database management system.

It allows applications to store, organise, retrieve and manage structured information.

We chose PostgreSQL because Fewwh will eventually need to manage:

- User profiles.
- Personal information.
- Tasks.
- Reminders.
- Preferences.
- Conversation history.

## Step 14: Creating the database

We installed and opened pgAdmin.

We connected our local PostgreSQL server and created a database named:

```text
Fewwh_db
```

### Database hierarchy

```text
PostgreSQL Server
       |
       v
   Fewwh_db
       |
       v
     public
       |
       v
     Tables
       |
       v
     users
```

### What we learned

- What a database is.
- What a database server is.
- What schemas are.
- What tables are.
- How databases organise information.

## Step 15: Creating the users table

We created a table named `users`.

SQL:

```sql
CREATE TABLE users (

    id SERIAL PRIMARY KEY,

    name VARCHAR(100) NOT NULL,

    email VARCHAR(150) UNIQUE NOT NULL,

    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP

);
```

### Understanding the table structure

| Column | Data type | Purpose |
|---|---|---|
| id | SERIAL | Automatically generated identifier |
| name | VARCHAR(100) | Stores the user's name |
| email | VARCHAR(150) | Stores the user's email |
| created_at | TIMESTAMPTZ | Stores the creation timestamp |

### Database constraints we learned

**PRIMARY KEY**

Uniquely identifies each record in the table.

**UNIQUE**

Prevents duplicate values in the specified column.

**NOT NULL**

Prevents a column from storing a NULL value.

**DEFAULT**

Provides a value automatically when one is not supplied.

**SERIAL**

Automatically generates integer values using a sequence.

## Step 16: Inserting user information

We inserted a sample user into the database.

```sql
INSERT INTO users (name, email)
VALUES ('Sakthi', 'sakthi@example.com');
```

## Step 17: Retrieving user information

We used:

```sql
SELECT * FROM users;
```

Example result:

| id | name | email |
|---|---|---|
| 1 | Sakthi | sakthi@example.com |

### What we learned

- SQL INSERT statements.
- SQL SELECT statements.
- How to retrieve records.
- How database constraints work.
- How PostgreSQL stores structured information.

## Step 18: Connecting Python to PostgreSQL

We used the psycopg library to connect our Python application to PostgreSQL.

Example connection:

```python
import psycopg

conn = psycopg.connect(
    host="localhost",
    port=5432,
    dbname="Fewwh_db",
    user="postgres",
    password="YOUR_DATABASE_PASSWORD"
)

print("PostgreSQL connected successfully!")

conn.close()
```

In the actual application, database credentials should be loaded from `.env`, not hardcoded.

### What we learned

- Connecting Python to a database.
- Understanding database connection parameters.
- Opening and closing database connections.
- The role of database drivers.

---

# 9. Testing PostgreSQL Connection

We created a separate module to test the database connection.

Command:

```powershell
python -m app.database
```

Our terminal confirmed:

```text
PostgreSQL connected successfully!
PostgreSQL 19.0 on x86_64-windows
```

This confirmed that our Python application could communicate with the PostgreSQL server.

---

# 10. Git and GitHub

## Step 19: Understanding Git

Git is a version control system.

It helps developers track changes to their code over time.

We used Git to maintain the development history of Fewwh.

## Step 20: Initialising Git

```bash
git init
```

This initialises a Git repository inside the project directory.

## Step 21: Adding project files

```bash
git add .
```

This stages the project files for a commit.

## Step 22: Creating our first commit

```bash
git commit -m "Initial commit: Fewwh AI project setup"
```

A commit records a snapshot of the staged changes.

## Step 23: Connecting GitHub

```bash
git branch -M main
```

```bash
git remote add origin YOUR_GITHUB_REPOSITORY_URL
```

## Step 24: Uploading the project

```bash
git push -u origin main
```

Our project was successfully uploaded to GitHub.

Repository: **Fewwh-AI**

---

# 11. Current Project Status

At this stage, Fewwh has:

- A structured Python project.
- A configured Python virtual environment.
- Gemini API integration.
- A basic conversational AI assistant.
- Customised assistant instructions.
- PostgreSQL database setup.
- A users table.
- Tested database connectivity.
- Git version control.
- A GitHub repository.

## 12. What We Have Learned So Far

| Area | Concepts |
|---|---|
| Python | Functions, loops, conditions, modules |
| Project structure | Packages, folders, file organisation |
| Environment | Virtual environments, pip, requirements |
| API integration | API clients, prompts, responses |
| Generative AI | LLMs, system instructions, model selection |
| Error handling | API errors, unavailable models |
| PostgreSQL | Databases, schemas, tables |
| SQL | CREATE, INSERT, SELECT |
| Database design | Primary key, UNIQUE, NOT NULL, DEFAULT |
| Python database integration | Psycopg, database connections |
| Git | Initialisation, staging, commits |
| GitHub | Remote repositories, pushing code |

---

# 13. Future Development Roadmap

The following features are planned, not yet implemented.

### Phase 1: Persistent User Memory

- Store user information in PostgreSQL.
- Retrieve user details when needed.
- Allow Fewwh to remember important information across sessions.

### Phase 2: Task Management

- Create tasks.
- Update tasks.
- Delete tasks.
- Track completed and pending tasks.
- Set priorities and deadlines.

### Phase 3: Personal Life Management

- Daily planning.
- Routine management.
- Reminder management.
- Schedule organisation.
- Personalised recommendations.

### Phase 4: AI Agent Capabilities

- Tool calling.
- Planning.
- Multi-step task execution.
- Decision-making.
- Human approval for important actions.

### Phase 5: User Interface

- Build a proper web interface.
- Connect the frontend to the Python backend.
- Make Fewwh accessible beyond the terminal.

---

# 14. Development Philosophy

This project is being built through practical learning.

Instead of simply following tutorials, the goal is to understand every component, write the code, encounter problems, debug them and improve the implementation.

Every development stage will be documented with:

1. The original code.
2. The improved code.
3. The reason for each improvement.
4. The concepts learned.
5. The errors encountered.
6. The final working implementation.

**The goal is not just to build an AI chatbot. The goal is to understand how to engineer a useful AI agent from the ground up.**

---

*Fewwh AI – Learning, building and improving one step at a time.*