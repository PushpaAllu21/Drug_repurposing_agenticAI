from transformers import pipeline


ner_pipeline = pipeline(

    "token-classification",

    model="d4data/biomedical-ner-all",

    aggregation_strategy="simple"
)


def extract_biomedical_entities(text):

    results = ner_pipeline(text)

    entities = {

        "drugs": [],
        "proteins": [],
        "genes": [],
        "diseases": [],
        "pathways": []
    }

    for item in results:

        word = item["word"].lower().strip()

        label = item["entity_group"]

        if label in ["Chemical"]:

            entities["drugs"].append(word)

        elif label in ["Gene"]:

            entities["genes"].append(word)

        elif label in ["Disease"]:

            entities["diseases"].append(word)

    # Remove duplicates
    for key in entities:

        entities[key] = list(
            set(entities[key])
        )

    return entities