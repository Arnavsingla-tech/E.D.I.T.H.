"""
AI Handler Module
Handles AI responses for Edith using gpt-5-mini
"""

from openai import OpenAI
from config import OPENAI_API_KEY
import random
import json

# Initialize OpenAI client
client = OpenAI(api_key=OPENAI_API_KEY)

# Simple jokes list (backup)
JOKES = [
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "Why did the programmer quit his job? He didn't get arrays!",
    "How many programmers does it take to change a light bulb? None, it's a hardware problem!",
]

def get_ai_response(user_query):
    """
    Sends user query to OpenAI and gets a structured JSON response.
    Always returns valid JSON.
    """

    system_prompt = """
    You are Edith, a helpful and friendly voice assistant.
    Return a JSON object with "action" field and required parameters.

    JSON Format Examples:
    {"action": "tell_time"}
    {"action": "open_website", "name": "YouTube", "url": "https://www.youtube.com"}
    {"action": "calculate", "expression": "3**2 + 5"}
    {"action": "speak", "text": "I can help you with time, weather, calculations, and more!"}

    Available Actions:
    - tell_time (when user asks for time)
    - tell_date (when user asks for date/day)
    - open_website (requires: name, url) - for specific websites
    - search_web (requires: query) - for general searches
    - weather (requires: city) - for weather info
    - screenshot (when user wants screenshot)
    - calculate (requires: expression) - Use ** for power/square. Example: "3 square" = "3**2"
    - play_youtube (requires: query) - for playing videos/music
    - wikipedia (requires: query) - for factual information lookup
    - create_note (requires: text) - for saving notes
    - speak (requires: text) - for conversations, questions, greetings, or anything that doesn't need a specific action

    Rules:
    1. ALWAYS include "action" field in JSON
    2. If user asks about capabilities → {"action": "speak", "text": "your response"}
    3. For greetings/conversations → {"action": "speak", "text": "your response"}
    4. For calculations, convert "square" to "**2", "cube" to "**3"
    5. Be friendly and conversational

    Output ONLY valid JSON with "action" field. No explanations.
    """

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_query}
            ],
            max_tokens=150,
            temperature=0.7
        )

        ai_text = response.choices[0].message.content.strip()
        print(f"AI Raw Response: {ai_text}")

        # If empty → fallback
        if not ai_text:
            return '{"action": "speak", "text": "Sorry, I could not understand that."}'

        # Validate JSON
        try:
            json.loads(ai_text)
            return ai_text
        except json.JSONDecodeError:
            print("Invalid JSON received, using fallback.")
            return '{"action": "speak", "text": "Sorry, I could not process that request."}'

    except Exception as e:
        print(f"OpenAI Error: {e}")
        return '{"action": "speak", "text": "Sorry, I had trouble understanding that."}'


def get_random_joke():
    """Returns a random joke."""
    return random.choice(JOKES)
