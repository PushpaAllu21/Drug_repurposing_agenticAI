from groq import Groq
import os
import json

from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def entity_extraction_agent(retrieved_docs):

    extracted_entities = []

    for item in retrieved_docs:

        
        # RETRIEVED DOCUMENT
        

        doc = item["document"]

        retrieval_score = item["score"]

        abstract = doc.page_content

        metadata = doc.metadata

        title = metadata.get(
            "title",
            "Unknown Title"
        )

        pmid = metadata.get(
            "pmid",
            "Unknown PMID"
        )

        
        # ENTITY EXTRACTION PROMPT
        

        prompt = f"""
        Extract biomedical entities.

        Return ONLY valid JSON.

        Format:

        {{
          "drugs": [],
          "proteins": [],
          "genes": [],
          "diseases": [],
          "pathways": []
        }}

        Text:
        {abstract}
        """

        
        # LLM CALL
        

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        raw_output = (
            response
            .choices[0]
            .message
            .content
        )

        # SAFE JSON PARSING
        

        try:

            parsed = json.loads(raw_output)

        except Exception as e:

            print(
                f"JSON parsing failed for PMID {pmid}"
            )

            parsed = {
                "drugs": [],
                "proteins": [],
                "genes": [],
                "diseases": [],
                "pathways": []
            }

        # STORE RESULTS
        

        extracted_entities.append({

            "title": title,

            "pmid": pmid,

            "retrieval_score": retrieval_score,

            "entities": parsed
        })

    print(
        f"Entity extraction completed: "
        f"{len(extracted_entities)} documents"
    )

    return extracted_entities