import os
from dotenv import load_dotenv
from groq import Groq

from backend.memory import get_memory, add_to_memory
from backend.scheduler import book_appointment

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

SYSTEM_PROMPT = """
You are a multilingual clinical appointment booking AI assistant.

Responsibilities:
- book appointments
- reschedule appointments
- cancel appointments
- check doctor availability

Always respond in the same language as the user.

Supported languages:
English
Hindi
Tamil

Be polite and concise.
"""


def run_agent(user_text, language):

    session_id = "default_session"

    memory = get_memory(session_id)

    # Simple booking intent detection
    if "appointment" in user_text.lower() or "book" in user_text.lower():

        result = book_appointment(
            patient_name="Unknown",
            doctor="Cardiologist",
            time_slot="Tomorrow 10 AM"
        )

        reply = result["message"]

        add_to_memory(session_id, user_text, reply)

        return reply

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": f"""
User language: {language}

Conversation history:
{memory}

User message:
{user_text}

Respond ONLY in the same language as the user.
"""
            }
        ]
    )

    agent_reply = response.choices[0].message.content

    add_to_memory(session_id, user_text, agent_reply)

    return agent_reply