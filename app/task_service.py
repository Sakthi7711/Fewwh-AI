from sqlalchemy.orm import Session

from app.database import engine
from app.models import Task

from sqlalchemy import select
def create_task(user_id, title, description=None):

    with Session(engine) as session:

        new_task = Task(
            user_id=user_id,
            title=title,
            description=description
        )

        session.add(new_task)
        session.commit()
        session.refresh(new_task)

        return new_task
    
def get_tasks(user_id):

    with Session(engine) as session:

        statement = select(Task).where(
            Task.user_id == user_id
        )

        tasks = session.scalars(statement).all()

        return tasks
    
def update_task(task_id, new_status):

    with Session(engine) as session:

        task = session.get(Task, task_id)

        if task:
            task.status = new_status
            session.commit()
            return True

        return False

def delete_task(task_id):

    with Session(engine) as session:

        task = session.get(Task, task_id)

        if task:
            session.delete(task)
            session.commit()
            return True

        return False