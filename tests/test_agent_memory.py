from app.agent import get_response_with_memory

response = get_response_with_memory(
    user_id=3,
    user_message="do i like fitness"
)

print("Fewwh:", response)