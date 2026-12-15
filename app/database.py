import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

# Load environment variables
load_dotenv()

# Get database URL
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL is missing from .env")

# Create database engine
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)


# Test database connection
def test_connection():

    try:
        with engine.connect() as connection:

            result = connection.execute(text("SELECT version()"))

            print("PostgreSQL connected successfully!")
            print(result.fetchone()[0])

    except Exception as error:
        print("Database connection failed!")
        print(error)


if __name__ == "__main__":
    test_connection()

from app.models import Base

Base.metadata.create_all(bind=engine)

print("Database tables created successfully!")