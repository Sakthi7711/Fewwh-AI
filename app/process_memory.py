from app.memory_extractor import extract_memory
from app.memory_service import save_memories


def process_memory(user_id, user_message):

    # Extract useful information using Gemini
    result = extract_memory(user_message)

    # Get the extracted memories
    memories = result["memories"]

    # Save them in PostgreSQL
    if memories:
        save_memories(user_id, memories)

    else:
        print("&->")