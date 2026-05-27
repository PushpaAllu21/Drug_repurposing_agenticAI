from tools.kegg_tool import search_kegg_pathway



def pathway_analysis_agent(extracted_entities):

    pathway_results = []

    for item in extracted_entities:

        entity_text = item["entities"]

        result = search_kegg_pathway(entity_text)

        pathway_results.append({
            "title": item["title"],
            "pathway_analysis": result
        })

    return pathway_results
