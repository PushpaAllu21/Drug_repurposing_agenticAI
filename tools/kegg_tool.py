import requests



def search_kegg_pathway(pathway_name):

    url = f"https://rest.kegg.jp/find/pathway/{pathway_name}"

    response = requests.get(url)

    return response.text
