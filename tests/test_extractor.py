from app.memory_extractor import extract_memory

message = """
My name is Sakthi. I'm studying BE Computer Science.
I'm preparing for Microsoft software engineering internships.
I prefer learning through practical projects.
"""

result = extract_memory(message)

for memory in result["memories"]:
    print("Content:", memory["content"])
    print("Category:", memory["category"])
    print("-------------------")