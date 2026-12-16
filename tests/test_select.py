from sqlalchemy.orm import Session

from app.database import engine
from app.models import User

with Session(engine) as session:

    user = session.get(User, 1)

    if user:
        user.email = "sakthi123@gmail.com"

        session.commit()

        print("User updated successfully!")
        print("ID:", user.id)
        print("Name:", user.name)
        print("Email:", user.email)

    else:
        print("User not found!")