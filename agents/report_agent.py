from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))



def report_agent(validation_output):

    prompt = f"""
    Generate a final biomedical research report.

    Include:
    - candidate drugs
    - pathways
    - mechanisms
    - evidence
    - PMIDs
    - confidence analysis

    Validation Data:
    {validation_output}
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
