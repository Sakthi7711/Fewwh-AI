# Fewwh AI – Personal AI Agent

> Building a personal AI agent from scratch, one step at a time.

## 1. Project Vision

Fewwh is a personal AI agent designed to help people manage their everyday lives.

The goal is to build an AI assistant that goes beyond answering questions. It should understand user needs, remember important information, organise tasks and eventually perform useful actions independently.

Unlike a traditional chatbot, Fewwh aims to provide personalised assistance using persistent memory, intelligent decision-making and external tools.

This project is being developed step by step while learning Python, Generative AI, LLMs, AI agents, database management and backend development.

### Technologies Used

- Python
- Google Gemini API
- PostgreSQL 19
- SQLAlchemy ORM
- Psycopg
- SQL
- python-dotenv
- Git and GitHub

---

# 2. Project Setup

## Step 1: Creating the project

We started by creating a project directory named `fewwwh`.

### Initial project structure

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

- Python project organisation.
- Modules and packages.
- Separation of application logic.
- Why project structure matters as applications grow.

## Step 2: Creating a virtual environment

```powershell
python -m venv venv
```

Activating the environment:

```powershell
.\venv\Scripts\Activate.ps1
```

A virtual environment creates an isolated Python environment for a particular project.

It allows us to install dependencies without affecting other Python projects.

## Step 3: Installing dependencies

```powershell
pip install google-genai python-dotenv
```

Later, when integrating PostgreSQL and SQLAlchemy:

```powershell
pip install sqlalchemy "psycopg[binary]" python-dotenv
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
- Managing dependencies.
- Using requirements.txt to reproduce the development environment.

---

# 3. Environment Variables and API Security

## Step 4: Creating the .env file

We created a `.env` file in the project root.

```env
GEMINI_API_KEY=your_api_key_here

DATABASE_URL=postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/fewwh_db
```

The actual credentials must remain private.

## Step 5: Creating config.py

We created `app/config.py` to load environment variables.

```python
import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY is missing from .env")
```

### What we learned

- Environment variables.
- Loading configuration using python-dotenv.
- Retrieving environment variables using `os.getenv()`.
- Protecting API keys and database credentials.

## Step 6: Understanding .gitignore

```gitignore
.env
venv/
__pycache__/
*.py[cod]
.DS_Store
```

This prevents sensitive files and unnecessary project files from being uploaded to GitHub.

---

# 4. Gemini API Integration

## Step 7: Understanding API communication

We wanted Fewwh to communicate with a Large Language Model.

A Large Language Model (LLM) is an AI model trained to understand and generate human language.

We used Google's Gemini API.

### How API communication works

```text
USER
  |
  | User message
  v
PYTHON APPLICATION
  |
  | API request
  v
GEMINI API
  |
  | Processes request
  v
GEMINI MODEL
  |
  | Generated response
  v
GEMINI API
  |
  | API response
  v
FEWWH
```

### Concepts learned

| Concept | Meaning |
|---|---|
| API | Interface that allows applications to communicate |
| API Key | Credential used to authenticate API access |
| Request | Information sent to an API |
| Response | Information returned by an API |
| LLM | Large Language Model |

## Step 8: Creating the Gemini client

We created a Gemini client using our API key.

```python
from google import genai
from app.config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)
```

The client allows our Python application to communicate with Gemini.

## Step 9: Sending the first request

Initially, we used `generate_content()`.

```python
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Hello, who are you?"
)

print(response.text)
```

### What we learned

- Creating an API client.
- Sending requests to an LLM.
- Understanding model names.
- Receiving generated responses.
- Accessing generated text using `response.text`.

---

# 5. Building the First Conversational Assistant

## Step 10: Creating the response function

Initially, we created a reusable function in `agent.py`.

```python
from google import genai
from app.config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

MODEL = "gemini-3.5-flash-lite"

def get_response(user_message):

    response = client.models.generate_content(
        model=MODEL,
        contents=user_message
    )

    return response.text
```

### What we learned

- Creating reusable functions.
- Passing arguments.
- Returning values.
- Separating AI logic from application logic.

## Step 11: Introducing conversation history

We wanted Fewwh to remember what was discussed earlier in an ongoing conversation.

Instead of independently generating every response, we introduced Gemini chat sessions.

```python
from google import genai
from app.config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

MODEL = "gemini-3.5-flash-lite"

chat = client.chats.create(model=MODEL)

def get_response(user_message):

    response = chat.send_message(user_message)

    return response.text
```

### What changed?

Previously:

```python
client.models.generate_content(...)
```

Now:

```python
chat.send_message(...)
```

The chat session maintains conversational context between messages within that session.

### What we learned

- Difference between individual API requests and chat sessions.
- Conversation history.
- Maintaining context across messages.
- Understanding session-based memory versus persistent memory.

**Important:** Gemini chat-session history is not the same as persistent memory stored in PostgreSQL.

---

# 6. Defining Fewwh's Identity

## Step 12: Introducing system instructions

We wanted Fewwh to behave like a personal life-management assistant rather than a generic chatbot.

We introduced system instructions.

```python
from google import genai
from google.genai import types
from app.config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

MODEL = "gemini-3.5-flash-lite"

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

chat = client.chats.create(
    model=MODEL,
    config=types.GenerateContentConfig(
        system_instruction=SYSTEM_INSTRUCTION
    )
)

def get_response(user_message):

    response = chat.send_message(user_message)

    return response.text
```

### What we learned

- What system instructions are.
- How prompts influence LLM behaviour.
- Defining an AI assistant's identity.
- Difference between a generic chatbot and a specialised assistant.

---

# 7. Creating the Terminal Interface

## Step 13: Creating main.py

We needed a way for users to interact with Fewwh through the terminal.

```python
from app.agent import get_response

def main():

    print("\n==============================")
    print("       FEWWH AI")
    print(" Your Personal AI Assistant")
    print("==============================\n")

    while True:

        user_message = input("You: ")

        if user_message.lower() == "exit":
            print("Fewwh: Goodbye!")
            break

        response = get_response(user_message)

        print("\nFewwh:", response)
        print()

if __name__ == "__main__":
    main()
```

Running the application:

```powershell
python -m app.main
```

### What we learned

- Taking user input.
- While loops.
- Conditional statements.
- Calling functions from other modules.
- The `__name__ == "__main__"` condition.
- Building a command-line application.

At this stage, we had successfully built our first conversational AI assistant.

---

# 8. Understanding API Errors

During development, we encountered different Gemini API errors.

### Error 1: 503 UNAVAILABLE

The selected model was temporarily experiencing high demand.

### Error 2: 404 NOT_FOUND

The selected model was unavailable.

We inspected the available models using:

```python
from google import genai
from app.config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

for model in client.models.list():
    print(model.name)
```

### What we learned

- API services can experience temporary failures.
- Model availability can change.
- How to inspect available models.
- Why applications need error handling.

---

# 9. PostgreSQL Integration

## Step 14: Why we needed a database

Until this stage, Fewwh could communicate with users, but it didn't have persistent storage for user information.

We decided to use PostgreSQL.

### What is PostgreSQL?

PostgreSQL is a relational database management system.

It allows applications to store, organise, retrieve and manage structured information.

We installed PostgreSQL 19 and pgAdmin 4.

## Step 15: Creating the database

We connected to our local PostgreSQL server and created:

```text
fewwh_db
```

### Database hierarchy

```text
PostgreSQL Server
       |
       v
    fewwh_db
       |
       v
     public
       |
       v
     Tables
```

### What we learned

- Database servers.
- Databases.
- Schemas.
- Tables.
- Relational database structure.

---

# 10. Understanding SQLAlchemy ORM

## Step 16: Introducing SQLAlchemy

Instead of writing every database operation using raw SQL, we introduced SQLAlchemy ORM.

ORM stands for Object Relational Mapper.

It allows us to define database tables using Python classes and interact with database records using Python objects.

We installed:

```powershell
pip install sqlalchemy "psycopg[binary]"
```

### What we learned

- What ORM means.
- How Python classes represent database tables.
- How SQLAlchemy communicates with PostgreSQL.
- Difference between database models and actual database tables.

## Step 17: Creating database.py

We created `app/database.py`.

Our database connection uses the `DATABASE_URL` environment variable.

The core implementation:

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
```

### Understanding the engine

The SQLAlchemy engine manages the connection between Python and PostgreSQL.

We use it whenever we need to communicate with the database.

## Step 18: Creating models.py

We created `app/models.py`.

First, we created a declarative base.

```python
from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import declarative_base
from sqlalchemy.sql import func

Base = declarative_base()
```

The `Base` class acts as the foundation for our database models.

## Step 19: Creating the User model

```python
class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(100), nullable=False)

    email = Column(String(150), unique=True, nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )
```

### Understanding the columns

| Column | Purpose |
|---|---|
| id | Unique user identifier |
| name | Stores user's name |
| email | Stores user's email |
| created_at | Automatically records creation time |

### Constraints learned

**PRIMARY KEY**

Uniquely identifies each record.

**NOT NULL**

Prevents a column from storing NULL values.

**UNIQUE**

Prevents duplicate non-null email values.

**DEFAULT**

Provides a default value when one isn't supplied.

**server_default=func.now()**

Allows the database to automatically generate the timestamp.

## Step 20: Creating actual database tables

We used:

```python
from app.models import Base

Base.metadata.create_all(bind=engine)

print("Database tables created successfully!")
```

This creates tables for models registered with the same declarative Base.

### Important distinction

- Models define the table structure.
- SQLAlchemy maps Python models to database tables.
- PostgreSQL actually stores the tables and records.

`create_all()` creates missing tables but does not recreate existing tables or automatically modify their structure.

---

# 11. Inserting User Information Using SQLAlchemy

## Step 21: Creating test_user.py

We created a separate file to insert a user into PostgreSQL.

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

### What we learned

**Session**

A session manages database interactions and transactions.

**session.add()**

Adds a new object to the session.

**session.commit()**

Commits pending changes to PostgreSQL.

**session.refresh()**

Refreshes the Python object with the latest database values.

We successfully inserted a user and verified the record using pgAdmin.

---

# 12. Database CRUD Operations

We then learned the four fundamental database operations.

CRUD stands for:

- Create
- Read
- Update
- Delete

## Step 22: CREATE

We used:

```python
session.add(new_user)
session.commit()
```

This inserts a new record into PostgreSQL.

## Step 23: READ – Retrieving all users

We created `test_select.py`.

```python
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.database import engine
from app.models import User

with Session(engine) as session:

    statement = select(User)

    users = session.scalars(statement).all()

    for user in users:

        print("ID:", user.id)
        print("Name:", user.name)
        print("Email:", user.email)
```

Equivalent SQL:

```sql
SELECT * FROM users;
```

### Concepts learned

- `select()`
- `session.scalars()`
- `.all()`
- Python for loops.

## Step 24: READ – Filtering using WHERE

We learned how to retrieve a specific user.

```python
statement = select(User).where(
    User.name == "Sakthi"
)
```

Equivalent SQL:

```sql
SELECT * FROM users
WHERE name = 'Sakthi';
```

We also learned:

```python
User.id == 1
```

to filter using the user's ID.

## Step 25: Retrieving the first matching record

```python
user = session.scalars(statement).first()
```

`.first()` returns the first matching record or `None` if no record is found.

## Step 26: Multiple conditions using AND

We learned to use `and_()`.

```python
from sqlalchemy import select, and_

statement = select(User).where(
    and_(
        User.name == "Sakthi",
        User.email == "sakthi@example.com"
    )
)
```

Both conditions must be true.

## Step 27: Multiple conditions using OR

We learned to use `or_()`.

```python
from sqlalchemy import select, or_

statement = select(User).where(
    or_(
        User.name == "Sakthi",
        User.email == "sakthi@example.com"
    )
)
```

At least one condition must be true.

## Step 28: Searching using LIKE

We learned how to search for patterns in database columns.

```python
statement = select(User).where(
    User.email.like("%gmail.com")
)
```

Pattern examples:

| Pattern | Meaning |
|---|---|
| `%gmail.com` | Ends with gmail.com |
| `gmail.com%` | Starts with gmail.com |
| `%gmail%` | Contains gmail |

## Step 29: UPDATE

We created `test_update.py`.

```python
from sqlalchemy.orm import Session

from app.database import engine
from app.models import User

with Session(engine) as session:

    user = session.get(User, 1)

    if user:

        user.email = "sakthi123@gmail.com"

        session.commit()

        print("User updated successfully!")

    else:
        print("User not found!")
```

### What we learned

- `session.get()` retrieves a record using its primary key.
- SQLAlchemy tracks changes to retrieved objects.
- Assigning a new value modifies the object.
- `session.commit()` saves the update.

We verified the updated email in pgAdmin.

## Step 30: DELETE

We created `test_delete.py`.

```python
from sqlalchemy.orm import Session

from app.database import engine
from app.models import User

with Session(engine) as session:

    user = session.get(User, 1)

    if user:

        session.delete(user)

        session.commit()

        print("User deleted successfully!")

    else:
        print("User not found!")
```

### What we learned

- `session.delete()` marks an object for deletion.
- `session.commit()` commits the deletion.
- How to remove a database record.

### CRUD summary

| Operation | SQLAlchemy | Status |
|---|---|---|
| CREATE | `session.add()` | Completed |
| READ | `select()` | Completed |
| UPDATE | Modify object + `commit()` | Completed |
| DELETE | `session.delete()` | Completed |

We successfully implemented all four CRUD operations.

---

# 13. Building Fewwh's Persistent Memory System

This was one of the biggest milestones in the project.

Until now, Fewwh could maintain context within an active Gemini chat session, but it couldn't independently store and retrieve user information across application restarts.

We decided to build persistent memory using PostgreSQL.

## Step 31: Understanding Conversation History vs Persistent Memory

### Conversation History

Stores the messages exchanged during an ongoing conversation.

Example:

```text
User: My name is Sakthi.

User: What is my name?

Fewwh: Your name is Sakthi.
```

This works through the Gemini chat session.

### Persistent Memory

Stores useful information about a user for future retrieval.

Example:

```text
Name: Sakthi

Education: BE Computer Science

Career Goal: Microsoft Software Engineering Internship

Preference: Practical project-based learning
```

These details are stored in PostgreSQL and can be retrieved in future conversations.

### Difference

| Conversation History | Persistent Memory |
|---|---|
| Stores conversational context | Stores useful user information |
| Session-based in our initial implementation | Stored in PostgreSQL |
| Maintains conversation flow | Maintains long-term user context |
| Can be lost when the session ends | Survives application restarts |

---

# 14. Creating the Memory Database Model

## Step 32: Adding the Memory model

We extended `app/models.py`.

```python
class Memory(Base):

    __tablename__ = "memories"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, nullable=False)

    content = Column(String, nullable=False)

    category = Column(String(100), nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )
```

### Understanding the columns

| Column | Purpose |
|---|---|
| id | Unique memory identifier |
| user_id | Identifies the memory owner |
| content | Stores the actual information |
| category | Classifies the memory |
| created_at | Records when the memory was created |

### Example memory records

| ID | User ID | Content | Category |
|---|---|---|---|
| 1 | 1 | Preparing for Microsoft internship | Career |
| 2 | 1 | Studying BE Computer Science | Education |
| 3 | 1 | Prefers practical projects | Preferences |

The `user_id` column allows us to associate memories with individual users.

**Current implementation note:** `user_id` is currently an integer column, not yet a foreign key. Proper relational constraints will be added as the multi-user architecture develops.

## Step 33: Creating the memories table

We used:

```python
Base.metadata.create_all(bind=engine)
```

SQLAlchemy detected the new Memory model and created the `memories` table in PostgreSQL.

We verified the table in pgAdmin.

### Important learning

Whenever `database.py` is imported, its top-level statements execute.

Since we currently call `create_all()` at module level, the table check happens whenever the database module is imported.

It does not create duplicate tables when executed repeatedly.

---

# 15. Manually Inserting and Retrieving Memories

## Step 34: Inserting a memory

We created `test_memory.py`.

```python
from sqlalchemy.orm import Session

from app.database import engine
from app.models import Memory

with Session(engine) as session:

    new_memory = Memory(
        user_id=1,
        content="Preparing for Microsoft internship",
        category="Career"
    )

    session.add(new_memory)

    session.commit()

    print("Memory saved successfully!")
```

### What we learned

We reused our SQLAlchemy knowledge to insert memory records.

## Step 35: Retrieving memories

We learned to retrieve memory records using:

```python
statement = select(Memory)
```

And filter them using:

```python
statement = select(Memory).where(
    Memory.user_id == 1
)
```

This retrieves memories belonging to a specific user.

### What we learned

- Reusing SELECT operations with different models.
- Filtering memories by user ID.
- Understanding why user-specific memory retrieval is important for multi-user applications.

---

# 16. Automatic Memory Extraction Using Gemini

Manually inserting every memory is not practical.

We wanted Fewwh to identify useful information automatically from conversations.

## Step 36: Creating memory_extractor.py

We created `app/memory_extractor.py`.

The purpose of this module is to identify useful long-term information from user messages.

Initially, we used a prompt instructing Gemini to identify:

- Personal details.
- Education.
- Career goals.
- Projects.
- Preferences.

The extraction function accepts a user message and sends it to Gemini.

### Initial extraction approach

```python
def extract_memory(user_message):

    response = client.models.generate_content(
        model=MODEL,
        contents=f"""
        {MEMORY_INSTRUCTION}

        User message: {user_message}
        """
    )

    return response.text
```

We successfully tested memory extraction using sample user information.

## Step 37: Introducing structured JSON output

Initially, Gemini returned ordinary text.

However, we wanted Python to process extracted information reliably.

We introduced JSON output.

### Why JSON?

Instead of receiving:

```text
Name: Sakthi
Education: BE Computer Science
Career Goal: Microsoft Internship
```

We wanted:

```json
{
    "memories": [
        {
            "content": "Name is Sakthi",
            "category": "Personal"
        },
        {
            "content": "Studying BE Computer Science",
            "category": "Education"
        },
        {
            "content": "Preparing for Microsoft internships",
            "category": "Career"
        }
    ]
}
```

## Step 38: Updated memory_extractor.py

We introduced the JSON library and Gemini's JSON response configuration.

```python
import json

from google import genai
from google.genai import types

from app.config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

MODEL = "gemini-3.5-flash-lite"

MEMORY_INSTRUCTION = """
You are a memory extraction system.

Identify useful long-term information about the user.

Extract:
- Personal details
- Education
- Career goals
- Projects
- Preferences

Ignore temporary or irrelevant information.

Return memories in JSON format with:
- content
- category

If there are no useful memories, return an empty memories list.
"""


def extract_memory(user_message):

    response = client.models.generate_content(
        model=MODEL,
        contents=f"""
        {MEMORY_INSTRUCTION}

        User message: {user_message}
        """,
        config=types.GenerateContentConfig(
            response_mime_type="application/json"
        )
    )

    return json.loads(response.text)
```

### What we learned

**JSON**

A structured format for representing data.

**response_mime_type**

Requests a JSON-formatted response from Gemini.

**json.loads()**

Converts JSON text into Python dictionaries and lists.

We successfully tested the extractor and retrieved individual memory categories and content.

---

# 17. Automatically Saving Memories to PostgreSQL

## Step 39: Creating memory_service.py

We created `app/memory_service.py`.

Its responsibility is to handle memory-related database operations.

### Saving extracted memories

```python
from sqlalchemy.orm import Session

from app.database import engine
from app.models import Memory


def save_memories(user_id, memories):

    with Session(engine) as session:

        for memory in memories:

            new_memory = Memory(
                user_id=user_id,
                content=memory["content"],
                category=memory["category"]
            )

            session.add(new_memory)

        session.commit()

        print("Memories saved successfully!")
```

### What we learned

- Passing structured data between functions.
- Using for loops to process multiple memories.
- Creating multiple SQLAlchemy objects.
- Saving multiple records in one transaction.
- Reusing database operations through separate functions.

## Step 40: Creating process_memory.py

We wanted to connect memory extraction and memory storage.

We created `app/process_memory.py`.

```python
from app.memory_extractor import extract_memory
from app.memory_service import save_memories


def process_memory(user_id, user_message):

    result = extract_memory(user_message)

    memories = result["memories"]

    if memories:

        save_memories(user_id, memories)

        print("Extracted memories:", len(memories))

    else:

        print("No useful memories found.")
```

### Understanding the workflow

```text
USER MESSAGE
     |
     v
GEMINI MEMORY EXTRACTION
     |
     v
STRUCTURED JSON
     |
     v
PYTHON PROCESSING
     |
     v
SQLALCHEMY
     |
     v
POSTGRESQL
```

### What we learned

- Connecting independent modules.
- Function composition.
- Separation of concerns.
- Passing data between application components.

We successfully tested the complete extraction and storage pipeline.

Gemini identified useful information and Python automatically inserted the extracted memories into PostgreSQL.

We verified the inserted records in pgAdmin.

---

# 18. Building Memory Retrieval

Saving information is only one part of persistent memory.

Fewwh also needs to retrieve stored information when required.

## Step 41: Creating get_user_memories()

We extended `memory_service.py`.

```python
from sqlalchemy import select


def get_user_memories(user_id):

    with Session(engine) as session:

        statement = select(Memory).where(
            Memory.user_id == user_id
        )

        memories = session.scalars(statement).all()

        result = []

        for memory in memories:

            result.append({
                "content": memory.content,
                "category": memory.category
            })

        return result
```

### What we learned

- Retrieving user-specific memories.
- Using SQLAlchemy SELECT queries.
- Converting database records into Python dictionaries.
- Using normal for loops to process database results.
- Returning structured data from functions.

## Step 42: Testing memory retrieval

We created `test_recall.py`.

```python
from app.memory_service import get_user_memories

memories = get_user_memories(user_id=1)

print("Retrieved Memories:\n")

for memory in memories:

    print("Content:", memory["content"])

    print("Category:", memory["category"])

    print("-----------------------")
```

We successfully retrieved stored memories from PostgreSQL.

Example:

```text
Retrieved Memories:

Content: User's name is Sakthi
Category: Personal

Content: Studying BE Computer Science
Category: Education

Content: Preparing for Microsoft internship
Category: Career
```

The actual database may contain additional records.

---

# 19. Connecting Persistent Memory with Gemini

Now that Fewwh could save and retrieve memories, we wanted Gemini to use those memories when generating responses.

## Step 43: Creating get_response_with_memory()

We extended `agent.py`.

First, we imported the retrieval function:

```python
from app.memory_service import get_user_memories
```

Then we created a separate response function.

```python
def get_response_with_memory(user_id, user_message):

    memories = get_user_memories(user_id)

    memory_context = ""

    for memory in memories:

        memory_context += f"- {memory['category']}: {memory['content']}\n"

    prompt = f"""
    Relevant information about the user:

    {memory_context}

    User message:

    {user_message}

    Use the stored information when relevant.
    If the memories don't contain the answer, don't invent information.
    """

    response = chat.send_message(prompt)

    return response.text
```

### What happens here?

**1. Retrieve memories**

```python
memories = get_user_memories(user_id)
```

Retrieves the user's stored memories from PostgreSQL.

**2. Prepare memory context**

```python
memory_context = ""
```

Creates an empty string.

A for loop adds each memory to the context.

**3. Construct the prompt**

We combine the retrieved memories with the user's current message.

**4. Send the request**

```python
response = chat.send_message(prompt)
```

Gemini receives both the memory context and the user's question.

### Architecture

```text
USER MESSAGE
     |
     v
MEMORY RETRIEVAL
     |
     v
POSTGRESQL
     |
     v
RETRIEVED MEMORIES
     |
     v
PROMPT CONSTRUCTION
     |
     v
GEMINI API
     |
     v
PERSONALISED RESPONSE
```

## Step 44: Testing memory-aware responses

We created `test_agent_memory.py`.

```python
from app.agent import get_response_with_memory

response = get_response_with_memory(
    user_id=1,
    user_message="What am I preparing for?"
)

print("Fewwh:", response)
```

Gemini successfully retrieved and used stored information to answer questions about the user's education and career goals.

### What we achieved

Fewwh could now answer questions using information stored in PostgreSQL rather than depending only on the current conversation.

This was our first successful implementation of memory-augmented generation.

---

# 20. Integrating Persistent Memory into the Actual Chatbot

Until this point, we tested memory functionality through separate Python files.

We wanted the actual terminal chatbot to use persistent memory.

## Step 45: Updating main.py

We replaced the normal response function with:

```python
from app.agent import get_response_with_memory
```

Inside the conversation loop:

```python
response = get_response_with_memory(
    user_id=1,
    user_message=user_message
)

print("\nFewwh:", response)
```

Now the actual Fewwh terminal application retrieves stored memories before generating responses.

We successfully tested questions about career goals and education.

## Step 46: Adding automatic memory storage

We identified another missing feature.

Fewwh could retrieve existing memories, but normal conversations were not automatically being stored.

We connected `process_memory()` to the terminal conversation loop.

Import:

```python
from app.process_memory import process_memory
```

After displaying the AI response:

```python
process_memory(
    user_id=1,
    user_message=user_message
)
```

### Current conversation workflow

```text
USER ENTERS MESSAGE
        |
        v
RETRIEVE EXISTING MEMORIES
        |
        v
SEND MESSAGE + MEMORIES TO GEMINI
        |
        v
GENERATE AI RESPONSE
        |
        v
DISPLAY RESPONSE
        |
        v
EXTRACT USEFUL INFORMATION
        |
        v
STORE MEMORIES IN POSTGRESQL
```

### Important implementation detail

Memory extraction currently happens after displaying the response.

This means the user receives the answer before the additional Gemini extraction request begins.

However, memory extraction still blocks the terminal from accepting the next message until it finishes.

Later, we can improve this using asynchronous background processing.

---

# 21. Current Project Structure

The project has evolved from a basic chatbot into a modular AI application.

The current structure is approximately:

```text
Fewwh-AI/
│
├── app/
│   ├── __init__.py
│   │
│   ├── main.py
│   ├── agent.py
│   ├── config.py
│   ├── database.py
│   ├── models.py
│   │
│   ├── memory_extractor.py
│   ├── memory_service.py
│   ├── process_memory.py
│   │
│   ├── test_user.py
│   ├── test_select.py
│   ├── test_update.py
│   ├── test_delete.py
│   ├── test_memory.py
│   ├── test_extractor.py
│   ├── test_process_memory.py
│   ├── test_recall.py
│   └── test_agent_memory.py
│
├── memory/
├── tools/
├── venv/
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

This represents the development structure; temporary test files may be reorganised later.

---

# 22. What We Have Learned So Far

| Area | Concepts |
|---|---|
| Python | Functions, loops, conditions, modules, packages |
| Project architecture | Separation of concerns, modular design |
| Environment | Virtual environments, pip, requirements |
| API integration | API clients, requests, responses |
| Generative AI | LLMs, system instructions, prompts |
| Conversation management | Gemini chat sessions, conversation history |
| JSON | Structured output, dictionaries, lists, `json.loads()` |
| PostgreSQL | Databases, schemas, tables |
| SQL | CREATE, INSERT, SELECT, UPDATE, DELETE |
| Database constraints | PRIMARY KEY, UNIQUE, NOT NULL, DEFAULT |
| SQLAlchemy | ORM, models, engine, sessions |
| Database transactions | Commit, rollback, refresh |
| Memory systems | Extraction, storage, retrieval, recall |
| AI architecture | Memory-augmented generation |
| Git | Initialisation, staging, commits |
| GitHub | Remote repositories, pushing code |

---

# 23. Current Development Status

### Completed

- [x] Python project setup.
- [x] Virtual environment.
- [x] Dependency management.
- [x] Environment variable configuration.
- [x] Gemini API integration.
- [x] Conversational chatbot.
- [x] System instructions.
- [x] Conversation history through Gemini chat sessions.
- [x] PostgreSQL installation and configuration.
- [x] SQLAlchemy integration.
- [x] User database model.
- [x] Memory database model.
- [x] Database table creation.
- [x] User insertion.
- [x] CRUD operations.
- [x] Memory extraction using Gemini.
- [x] Structured JSON output.
- [x] Automatic memory storage.
- [x] User-specific memory retrieval.
- [x] Memory-aware Gemini responses.
- [x] Persistent memory integration into the terminal chatbot.
- [x] Automatic memory extraction from normal terminal messages.

### Improvements still required

- [ ] Duplicate memory detection.
- [ ] Updating existing memories.
- [ ] Deleting outdated memories.
- [ ] Relevant memory retrieval instead of retrieving every memory.
- [ ] Memory importance and prioritisation.
- [ ] Better API error handling.
- [ ] Asynchronous memory processing.
- [ ] Proper database foreign keys and relationships.
- [ ] Multi-user authentication.

---

# 24. Future Development Roadmap

The following features are planned.

## Phase 4: Task Management

- Create tasks.
- Retrieve tasks.
- Update tasks.
- Delete tasks.
- Track completed and pending tasks.
- Manage task priorities.
- Store deadlines.

## Phase 5: Reminder System

- Create reminders.
- Schedule notifications.
- Manage recurring reminders.
- Retrieve upcoming reminders.

## Phase 6: AI Agent Capabilities

- Gemini function calling.
- Tool integration.
- Intelligent tool selection.
- Multi-step task execution.
- Planning and decision-making.
- Human approval for important actions.

## Phase 7: Conversation Management

- Better conversation organisation.
- Context management.
- Relevant memory retrieval.
- Improved long-term personalisation.

## Phase 8: FastAPI Backend

- Build a REST API.
- Connect the AI agent to backend endpoints.
- Manage users and application data.
- Introduce proper authentication.

## Phase 9: Frontend Development

- Build a web interface.
- Create login and registration.
- Build a conversational interface.
- Display tasks and reminders.
- Provide a personalised dashboard.

## Phase 10: Multi-user Support

- Individual user accounts.
- Separate conversations.
- Individual persistent memories.
- User-specific tasks.
- Usage monitoring.
- API cost management.

## Phase 11: Testing and Deployment

- Application testing.
- Database optimisation.
- Error handling.
- Security improvements.
- Cloud deployment.
- Making Fewwh accessible to friends.

---

# 25. Development Philosophy

Fewwh is being developed through practical learning rather than simply copying tutorials.

The development process focuses on:

1. Understanding each concept before implementation.
2. Writing code independently whenever possible.
3. Testing every feature.
4. Debugging errors and understanding their causes.
5. Improving the architecture gradually.
6. Documenting every major development milestone.

The goal is to understand how an AI application works internally, from API communication and database management to memory systems and autonomous tool execution.

**The objective is not just to build another chatbot. It is to engineer a useful personal AI agent from the ground up.**

---

*Fewwh AI – Learning, building and improving one step at a time.*