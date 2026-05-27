from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))



def validation_agent(hypotheses, papers):

    prompt = f"""
    Validate these drug repurposing hypotheses.

    Use scientific evidence.

    Mention:
    - supporting evidence
    - contradictory evidence
    - confidence level
    - PMIDs

    Hypotheses:
    {hypotheses}

    Papers:
    {papers}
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
