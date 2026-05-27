from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def planner_agent(user_query):

    prompt = f"""
    You are a biomedical workflow planner.

    User Query:
    {user_query}

    Decide:
    1. Disease
    2. Required biomedical entities
    3. Required pathway analysis
    4. Drug repurposing objectives

    Return structured workflow plan.
    """

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content
