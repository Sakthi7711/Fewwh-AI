from sqlalchemy.orm import Session
from sqlalchemy import select
from app.database import engine
from app.models import Reminder


def create_reminder(user_id, title, remind_at):

    with Session(engine) as session:

        new_reminder = Reminder(
            user_id=user_id,
            title=title,
            remind_at=remind_at
        )

        session.add(new_reminder)
        session.commit()
        session.refresh(new_reminder)

        return new_reminder

def get_reminders(user_id):

    with Session(engine) as session:

        statement = select(Reminder).where(
            Reminder.user_id == user_id
        )

        reminders = session.scalars(statement).all()

        return reminders

def delete_reminder(reminder_id):

    with Session(engine) as session:

        reminder = session.get(Reminder, reminder_id)

        if reminder:
            session.delete(reminder)
            session.commit()
            return True

        return False