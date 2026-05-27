from agents.planner_agent import planner_agent
from agents.literature_agent import literature_agent
from agents.entity_extraction_agent import entity_extraction_agent
from agents.pathway_analysis_agent import pathway_analysis_agent
from agents.drug_matching_agent import drug_matching_agent
from agents.hypothesis_agent import hypothesis_agent
from agents.validation_agent import validation_agent
from agents.report_agent import report_agent

from knowledge_graph.graph_builder import build_knowledge_graph
from knowledge_graph.graph_query import query_related_drugs
from knowledge_graph.visualize_graph import visualize_graph

from src.drug_ranking import rank_drugs

from main_pipeline.workflow_state import create_workflow_state


user_query = "Suggest repurposing candidates for pancreatic cancer"

state = create_workflow_state(user_query)


# Planner
state["plan"] = planner_agent(user_query)

print("\nPLANNER COMPLETE\n")


# Literature
state["papers"] = literature_agent(user_query)

print("\nPAPERS RETRIEVED\n")


# Entity Extraction
state["entities"] = entity_extraction_agent(
    state["papers"]
)

print("\nEXTRACTED ENTITIES\n")

for item in state["entities"][:2]:

    print("\nTITLE:\n")
    print(item["title"])

    print("\nENTITIES:\n")
    print(item["entities"])



# Knowledge Graph
kg = build_knowledge_graph(state["entities"])

print("\nKNOWLEDGE GRAPH BUILT\n")

# Visualize the knowledge graph
visualize_graph(kg)

# Pathway Analysis
state["pathways"] = pathway_analysis_agent(
    state["entities"]
)

print("\nPATHWAY ANALYSIS COMPLETE\n")


# Drug Matching
state["drug_matches"] = drug_matching_agent(
    state["pathways"]
)

print("\nDRUG MATCHING COMPLETE\n")

#drug ranking
ranked_drugs = rank_drugs(kg)

print("\nRANKED DRUGS\n")

print(ranked_drugs[:10])


# Hypothesis Generation
state["hypotheses"] = hypothesis_agent(
    state["drug_matches"]
)

print("\nHYPOTHESES GENERATED\n")


# Validation
state["validated"] = validation_agent(
    state["hypotheses"],
    state["papers"]
)

print("\nVALIDATION COMPLETE\n")



# Final Report
state["final_report"] = report_agent(
    state["validated"]
)

print("\nFINAL REPORT\n")
print(state["final_report"])


# Example KG Query
print("\nGRAPH QUERY RESULTS\n")

related = query_related_drugs(
    kg,
    "pancreatic cancer"
)

print(related)
