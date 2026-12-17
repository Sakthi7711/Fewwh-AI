from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import declarative_base
from sqlalchemy.sql import func

Base = declarative_base()


class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(100), nullable=False)

    email = Column(String(150), unique=True, nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

class memory(Base):
    
    __tablename__ = "memory"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, nullable=False)

    content = Column(String, nullable=False)

    category = Column(String(100), nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False)

    title = Column(String(200), nullable=False)
    description = Column(String, nullable=True)

    status = Column(String(50), default="pending")

    due_date = Column(DateTime(timezone=True), nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

class Reminder(Base):
    __tablename__ = "reminders"

    id = Column(Integer, primary_key=True, index=True)
    
    user_id = Column(Integer, nullable=False)

    title = Column(String(200), nullable=False)

    remind_at = Column(DateTime(timezone=True), nullable=False)

    status = Column(String(50), default="pending")

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )
