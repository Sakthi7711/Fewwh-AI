# Fewwh – Personal AI Agent

## 1. Project Vision

Fewwh is a personal AI agent designed to help people manage their everyday lives.

The goal is to build an AI assistant that goes beyond answering questions. It should understand user needs, remember important information, organise tasks and eventually perform useful actions independently.

I'm developing this project step by step to understand how real-world AI applications are designed and implemented.

---

# 2. Development Journey

## Stage 1 – Python Project Setup

### Project Structure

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
├── .env
├── .gitignore
└── requirements.txt
```

### What we learned

**1. Virtual Environments**

Created an isolated Python environment for the project.

Command:

```powershell
python -m venv venv
```

Activated it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Why?

- Keeps project dependencies isolated.
- Prevents conflicts between different Python projects.
- Makes dependency management easier.

**2. Environment Variables**

Created a `.env` file to store sensitive information such as API keys and database credentials.

Example:

```env
GEMINI_API_KEY=your_api_key
DATABASE_URL=your_database_url
```

We used `python-dotenv` to load these values.

**3. Git Ignore**

Created `.gitignore`:

```gitignore
.env
venv/
__pycache__/
*.pyc
```

Learned why API keys, virtual environments and generated Python files should not be uploaded to GitHub.

---

## Stage 2 – Gemini API Integration

### Objective

Connect Fewwh to Google's Gemini API to generate AI responses.

### Libraries

```python
from google import genai
```

We used the Google GenAI Python SDK to communicate with Gemini.

### API Configuration

We loaded the API key from the environment:

```python
import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
```

### Creating the Gemini Client

```python
from google import genai

client = genai.Client(
    api_key=GEMINI_API_KEY
)
```

### What we learned

- What an API is.
- How an application communicates with an external AI model.
- What an API key does.
- How to initialise an LLM client.
- How model selection works.
- Why models can have availability and rate-limit restrictions.

### Model Selection

We initially explored available Gemini models using:

```python
from google import genai
from app.config import GEMINI_API_KEY

client = genai.Client(
    api_key=GEMINI_API_KEY
)

for model in client.models.list():
    print(model.name)
```

We encountered model availability errors and changed to the model recommended by Google's error response.

Current model configuration:

```python
MODEL = "gemini-3.5-flash-lite"
```

---

## Stage 3 – Building the AI Agent

### Objective

Create a basic conversational AI assistant.

### Conversation Implementation

We created a chat session using Gemini:

```python
chat = client.chats.create(
    model=MODEL
)
```

Created a function to generate responses:

```python
def get_response(user_message):

    response = chat.send_message(user_message)

    return response.text
```

### What we learned

**1. LLM**

A Large Language Model is an AI model trained to understand and generate human language.

**2. Chat Session**

A chat session allows us to maintain conversation context across multiple messages.

**3. Function**

We created `get_response()` to separate AI response generation from the rest of the application.

**4. Conversation History**

Tested whether Fewwh could remember information within an active conversation.

Example:

```text
You: My name is Sakthi.

Fewwh: Hello Sakthi!

You: Say my name.

Fewwh: Sakthi!
```

Learned the difference between a single API request and a conversation maintained through a chat session.

---

## Stage 4 – System Instructions and Agent Identity

### Objective

Give Fewwh its own identity, purpose and behaviour.

### System Instructions

We introduced:

```python
from google.genai import types
```

Defined the system instruction:

```python
SYSTEM_INSTRUCTION = """
You are Fewwh, a personal AI assistant.

Your purpose is to help users manage their everyday lives
and solve practical problems.

Your responsibilities include:
1. Helping users organise their tasks.
2. Helping manage schedules and routines.
3. Providing useful suggestions.
4. Helping users make informed decisions.
5. Communicating naturally and clearly.

Behaviour rules:
- Be friendly and conversational.
- Keep responses clear and practical.
- Understand the user's context before responding.
- Ask questions when important information is missing.
- Never claim to have completed an action unless you actually have.
- Be honest about your limitations.
"""
```

Passed the instructions when creating the chat:

```python
chat = client.chats.create(
    model=MODEL,
    config=types.GenerateContentConfig(
        system_instruction=SYSTEM_INSTRUCTION
    )
)
```

### What we learned

- What system instructions are.
- How to define an AI assistant's role.
- How to control an LLM's behaviour.
- The difference between user messages and system instructions.
- Why an AI assistant needs clearly defined responsibilities.

Tested Fewwh with questions such as:

```text
Who are you?

What can you help me with?

I have too many tasks and don't know where to start.
```

Fewwh successfully responded according to its defined role.

---

## Stage 5 – PostgreSQL Database Setup

### Objective

Introduce permanent data storage for Fewwh.

Until this stage, conversation context existed within the active chat session.

We needed a database to store information beyond the current session.

### Technology Selection

| Technology | Purpose |
|---|---|
| PostgreSQL | Relational database |
| pgAdmin 4 | Database management interface |
| SQLAlchemy | Python ORM |
| Psycopg | PostgreSQL driver |
| python-dotenv | Environment variable management |

### Database Creation

Installed PostgreSQL and registered the local server through pgAdmin.

Created a database:

```sql
CREATE DATABASE fewwh_db;
```

Database name:

```text
fewwh_db
```

### What we learned

- What a relational database is.
- What a database server does.
- What a database contains.
- How pgAdmin connects to PostgreSQL.
- Difference between a database and a table.
- Basic SQL database creation.

---

## Stage 6 – Connecting Python to PostgreSQL

### Objective

Allow Fewwh's Python application to communicate with PostgreSQL.

### Installing Dependencies

```powershell
pip install sqlalchemy "psycopg[binary]" python-dotenv
```

### Database Configuration

Stored the database URL in `.env`:

```env
DATABASE_URL=postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/fewwh_db
```

The password should remain private.

### Creating database.py

```python
import os

from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL is missing from .env")

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)


def test_connection():

    try:
        with engine.connect() as connection:

            result = connection.execute(
                text("SELECT version()")
            )

            print("PostgreSQL connected successfully!")
            print(result.fetchone()[0])

    except Exception as error:
        print("Database connection failed!")
        print(error)


if __name__ == "__main__":
    test_connection()
```

### Running the Connection Test

```powershell
python -m app.database
```

Successful output:

```text
PostgreSQL connected successfully!
PostgreSQL 19.0 ...
```

### What we learned

- What a database connection is.
- How connection URLs work.
- What SQLAlchemy is.
- What a database engine does.
- What `engine.connect()` does.
- How to execute a basic SQL query using Python.
- How to test database connectivity.

---

## Stage 7 – SQLAlchemy Models

### Objective

Define database table structures using Python classes.

Created:

```text
app/models.py
```

### Model Implementation

```python
from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import declarative_base
from sqlalchemy.sql import func

Base = declarative_base()


class User(Base):

    __tablename__ = "users"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    name = Column(
        String(100),
        nullable=False
    )

    email = Column(
        String(150),
        unique=True,
        nullable=True
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )
```

### What we learned

**1. ORM**

ORM stands for Object Relational Mapper.

It allows us to represent database tables using Python classes.

**2. Declarative Base**

```python
Base = declarative_base()
```

Creates the base class used by SQLAlchemy models.

**3. Model Class**

```python
class User(Base):
```

Defines a database model.

**4. Table Name**

```python
__tablename__ = "users"
```

Specifies the corresponding PostgreSQL table name.

**5. Primary Key**

```python
primary_key=True
```

Uniquely identifies each record.

**6. Nullable**

```python
nullable=False
```

Prevents a column from containing NULL values.

**7. Unique Constraint**

```python
unique=True
```

Prevents duplicate non-NULL email values.

**8. Default Timestamp**

```python
server_default=func.now()
```

Uses the database's current timestamp when a record is inserted.

### Important Concept

A SQLAlchemy model defines the table structure in Python.

It does not automatically create the actual PostgreSQL table merely by defining the class.

We must explicitly create the table.

### Creating the Actual Table

Added to `database.py`:

```python
from app.models import Base

Base.metadata.create_all(bind=engine)

print("Database tables created successfully!")
```

Executed:

```powershell
python -m app.database
```

Verified the resulting `users` table in pgAdmin.

---

## Stage 8 – First Database Operation: INSERT

### Objective

Insert user information into PostgreSQL using Python.

Created:

```text
app/test_user.py
```

### Implementation

```python
from sqlalchemy.orm import Session

from app.database import engine
from app.models import User


with Session(engine) as session:

    new_user = User(
        name="Sakthi",
        email="sakthi@example.com"
    )

    session.add(new_user)

    session.commit()

    session.refresh(new_user)

    print("User created successfully!")
    print("User ID:", new_user.id)
    print("Name:", new_user.name)
    print("Email:", new_user.email)
```

### Understanding the Operations

**1. Create a Session**

```python
with Session(engine) as session:
```

Creates a database session to manage database operations.

**2. Create a Python Object**

```python
new_user = User(
    name="Sakthi",
    email="sakthi@example.com"
)
```

Creates an object using our User model.

At this point, the record has not been committed to the database.

**3. Add the Object**

```python
session.add(new_user)
```

Adds the object to the session's pending changes.

**4. Commit**

```python
session.commit()
```

Commits the transaction and saves the record to PostgreSQL.

**5. Refresh**

```python
session.refresh(new_user)
```

Retrieves the latest database values, including the generated ID and timestamp.

### Successful Result

Verified the inserted record using pgAdmin:

| id | name | email |
|---|---|---|
| 1 | Sakthi | sakthi@example.com |

### What we learned

- What CRUD operations are.
- How Python objects represent database records.
- How SQLAlchemy sessions work.
- How `session.add()` works.
- Why `session.commit()` is required.
- How database-generated values are retrieved.
- How to verify inserted data using pgAdmin.

---

# 3. Current Development Status

| Feature | Status |
|---|---|
| Python project setup | Completed |
| Gemini API integration | Completed |
| Basic AI conversation | Completed |
| Conversation history within session | Completed |
| System instructions | Completed |
| Fewwh identity | Completed |
| PostgreSQL installation | Completed |
| Database creation | Completed |
| Python-PostgreSQL connection | Completed |
| SQLAlchemy models | Completed |
| Users table creation | Completed |
| First user insertion | Completed |
| SELECT operation through Python | Pending |
| UPDATE operation | Pending |
| DELETE operation | Pending |
| Persistent conversation history | Pending |
| Long-term memory | Pending |
| Task management | Pending |
| Scheduling and reminders | Pending |
| AI tool execution | Pending |

---

# 4. Planned Future Development

The following features are planned, not yet implemented.

### Database and Memory
- Retrieve user information.
- Store conversation history permanently.
- Extract useful information from conversations.
- Build long-term memory.
- Retrieve relevant memories when needed.
- Explore embeddings and pgvector.

### Personal Life Management
- Task creation and tracking.
- Daily planning.
- Scheduling and reminders.
- User preferences.
- Context-aware suggestions.

### AI Agent Capabilities
- Tool execution.
- External API integrations.
- Multi-step task workflows.
- Human confirmation for important actions.
- Error handling and fallback mechanisms.

---

# 5. Development Philosophy

Fewwh is being developed incrementally.

The focus is not simply to make an AI chatbot work, but to understand how the individual components of a real-world AI product work together.

Each stage involves:

1. Understanding the concept.
2. Implementing it using Python.
3. Testing the implementation.
4. Understanding the errors and fixing them.
5. Documenting what was learned.

**Current milestone:** Successfully connected a Gemini-powered AI assistant to PostgreSQL and created its first user record.