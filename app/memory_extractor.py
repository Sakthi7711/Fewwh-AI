import json

from google import genai
from google.genai import types

from app.config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

MODEL = "gemini-3.5-flash-lite"

MEMORY_INSTRUCTION = """
You are a memory extraction system.

Identify useful long-term information about the user.

Extract:
- Personal details
- Education
- Career goals
- Projects
- Preferences

Ignore temporary or irrelevant information.

Return memories in JSON format with:
- content
- category

If there are no useful memories, return an empty memories list.
"""


def extract_memory(user_message):

    response = client.models.generate_content(
        model=MODEL,
        contents=f"""
        {MEMORY_INSTRUCTION}

        User message: {user_message}
        """,
        config=types.GenerateContentConfig(
            response_mime_type="application/json"
        )
    )

    return json.loads(response.text)