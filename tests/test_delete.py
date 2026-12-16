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