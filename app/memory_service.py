from sqlalchemy.orm import Session

from sqlalchemy import select
from app.database import engine
from app.models import memory
def get_user_memories(user_id):

    with Session(engine) as session:

        statement = select(memory).where(
            memory.user_id == user_id
        )

        memories = session.scalars(statement).all()

        result = []

        for m in memories:

            result.append({
                "content": m.content,
                "category": m.category
            })

        return result

def save_memories(user_id, memories):

    with Session(engine) as session:

        for m in memories:

            new_memory = memory(
                user_id=user_id,
                content=m["content"],
                category=m["category"]
            )

            session.add(new_memory)

        session.commit()

        print("Memories saved successfully!")