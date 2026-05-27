from src.biomedical_ner import (
    extract_biomedical_entities
)


def entity_extraction_agent(retrieved_docs):

    extracted_entities = []

    for item in retrieved_docs:

        doc = item["document"]

        retrieval_score = item["score"]

        text = doc.page_content

        metadata = doc.metadata

        entities = extract_biomedical_entities(
            text
        )

        extracted_entities.append({

            "title": metadata.get(
                "title",
                ""
            ),

            "pmid": metadata.get(
                "pmid",
                ""
            ),

            "retrieval_score":
                retrieval_score,

            "entities": entities
        })

    return extracted_entities