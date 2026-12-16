from sqlalchemy.orm import Session

from app.database import engine
from app.models import memory

with Session(engine) as session:

    new_memory = memory(
        user_id=1,
        content="Preparing for Microsoft internship",
        category="Career"
    )

    session.add(new_memory)
    session.commit()

    print("Memory saved successfully!")