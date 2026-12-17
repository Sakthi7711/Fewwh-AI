from app.task_service import create_task, get_tasks,update_task,delete_task
# Retrieve tasks
tasks = get_tasks(user_id=1)

for task in tasks:
    print("ID:", task.id)
    print("Title:", task.title)
    print("Description:", task.description)
    print("Status:", task.status)
    print("-------------------")

result = update_task(5, "pending")

if result:
    print("Task updated successfully!")
else:
    print("Task not found!")

tasks1 = get_tasks(user_id=1)

for task in tasks1:
    print("ID:", task.id)
    print("Title:", task.title)
    print("Description:", task.description)
    print("Status:", task.status)
    print("-------------------")
