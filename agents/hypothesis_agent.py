from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))



def hypothesis_agent(drug_matches):

    prompt = f"""
    Generate biomedical drug repurposing hypotheses.

    Explain:
    - why the drug may work
    - affected pathways
    - disease mechanisms
    - possible therapeutic benefit

    Data:
    {drug_matches}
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
