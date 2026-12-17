from datetime import datetime, timedelta

from app.reminder_service import create_reminder

reminder = create_reminder(
    user_id=1,
    title="Study DSA",
    remind_at=datetime.now() + timedelta(seconds=10)
)

print("Reminder created!")
print("ID:", reminder.id)
print("Title:", reminder.title)
print("Remind at:", reminder.remind_at)
print("Status:", reminder.status)