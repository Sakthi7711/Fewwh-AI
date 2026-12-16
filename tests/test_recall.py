from app.memory_service import get_user_memories

memories = get_user_memories(user_id=1)

print("Retrieved Memories:\n")

for memory in memories:
    print("Content:", memory["content"])
    print("Category:", memory["category"])
    print("-----------------------")