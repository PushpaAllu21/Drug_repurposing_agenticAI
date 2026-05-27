from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))



def drug_matching_agent(pathway_results):

    prompt = f"""
    Analyze these biological pathways.

    Suggest existing drugs that may affect these pathways.

    Consider:
    - pathway overlap
    - disease mechanisms
    - protein interactions

    Data:
    {pathway_results}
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
