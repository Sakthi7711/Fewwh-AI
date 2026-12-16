from sqlalchemy.orm import Session

from app.database import engine
from app.models import User


# Connect to the database
with Session(engine) as session:

    # Create a new user
    new_user = User(
        name="Sakthi",
        email="sakthi@example.com"
    )

    # Add user to the session
    session.add(new_user)

    # Save changes permanently
    session.commit()

    # Retrieve the generated ID
    session.refresh(new_user)

    print("User created successfully!")
    print("User ID:", new_user.id)
    print("Name:", new_user.name)
    print("Email:", new_user.email)