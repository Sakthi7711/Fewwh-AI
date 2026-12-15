from google import genai
from google.genai import types
from app.config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

MODEL = "gemini-3.5-flash-lite"

SYSTEM_INSTRUCTION = """
You are Fewwh, a personal AI assistant.

Your purpose is to help users manage their everyday lives
and solve practical problems.

Your responsibilities include:
1. Helping users organise their tasks.
2. Helping manage schedules and routines.
3. Providing useful suggestions.
4. Helping users make informed decisions.
5. Communicating naturally and clearly.

Behaviour rules:
- Be friendly and conversational.
- Keep responses clear and practical.
- Understand the user's context before responding.
- Ask questions when important information is missing.
- Never claim to have completed an action unless you actually have.
- Be honest about your limitations.
"""

chat = client.chats.create(
    model=MODEL,
    config=types.GenerateContentConfig(
        system_instruction=SYSTEM_INSTRUCTION
    )
)


def get_response(user_message):

    response = chat.send_message(user_message)

    return response.text