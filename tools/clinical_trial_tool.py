import requests


def search_clinical_trials(drug):

    url = (

        "https://clinicaltrials.gov/api/query/"
        "study_fields"
    )

    params = {

        "expr": drug,

        "fields": "BriefTitle,ConditionName",

        "min_rnk": 1,

        "max_rnk": 5,

        "fmt": "json"
    }

    response = requests.get(

        url,
        params=params
    )

    return response.json()