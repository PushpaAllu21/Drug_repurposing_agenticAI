def create_workflow_state(user_query):

    return {
        "user_query": user_query,
        "plan": None,
        "papers": None,
        "entities": None,
        "pathways": None,
        "drug_matches": None,
        "hypotheses": None,
        "validated": None,
        "final_report": None
    }
