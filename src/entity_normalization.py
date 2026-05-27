DISEASE_SYNONYMS = {

    "pdac": "pancreatic cancer",

    "pancreatic ductal adenocarcinoma":
        "pancreatic cancer",

    "hepatocellular carcinoma":
        "liver cancer",

    "nsclc":
        "lung cancer"
}


def normalize_entity(entity):

    entity = entity.lower().strip()

    return DISEASE_SYNONYMS.get(
        entity,
        entity
    )