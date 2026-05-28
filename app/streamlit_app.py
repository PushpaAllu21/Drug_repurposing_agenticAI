import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            ".."
        )
    )
)
import streamlit as st

from agents.literature_agent import literature_agent

from agents.entity_extraction_agent import (
    entity_extraction_agent
)

from agents.pathway_analysis_agent import (
    pathway_analysis_agent
)

from agents.drug_matching_agent import (
    drug_matching_agent
)

from agents.hypothesis_agent import (
    hypothesis_agent
)

from agents.validation_agent import (
    validation_agent
)

from agents.report_agent import report_agent

from knowledge_graph.graph_builder import (
    build_knowledge_graph
)

from knowledge_graph.graph_query import (
    query_related_drugs
)

from src.drug_ranking import rank_drugs


# =========================
# PAGE CONFIG
# =========================

st.set_page_config(

    page_title="Biomedical Agentic AI",

    layout="wide"
)


# =========================
# TITLE
# =========================

st.title(
    "🧬 Retrieval-Augmented Agentic Biomedical AI"
)

st.markdown(
    """
    Drug Repurposing Research Assistant
    using:
    
    - Hybrid Retrieval
    - Knowledge Graphs
    - Biomedical NLP
    - Agentic AI Workflow
    """
)


# =========================
# SIDEBAR
# =========================

st.sidebar.header("Research Query")

user_query = st.sidebar.text_input(

    "Enter Disease / Research Topic",

    "pancreatic cancer"
)

run_button = st.sidebar.button(
    "Run Analysis"
)


# =========================
# MAIN PIPELINE
# =========================

if run_button:

    # =========================
    # RETRIEVAL
    # =========================

    with st.spinner(
        "Retrieving biomedical evidence..."
    ):

        retrieved_chunks = literature_agent(
        user_query
    )

        if not retrieved_chunks:

            st.error(
            "No biomedical evidence retrieved."
        )

        st.stop()

    st.success("Retrieval Complete")


    # =========================
    # SHOW RETRIEVED EVIDENCE
    # =========================

    st.header("📚 Retrieved Evidence")

    for i, item in enumerate(retrieved_chunks):

        doc = item["document"]

        score = item["score"]

        with st.expander(
            f"Retrieved Chunk {i+1}"
        ):

            st.write(
                f"Retrieval Score: "
                f"{score:.2f}"
            )

            st.write(
                doc.page_content
            )


    # =========================
    # ENTITY EXTRACTION
    # =========================

    with st.spinner(
        "Extracting biomedical entities..."
    ):

        entities = entity_extraction_agent(
            retrieved_chunks
        )

    st.success(
        "Entity Extraction Complete"
    )


    # =========================
    # SHOW ENTITIES
    # =========================

    st.header("🧪 Extracted Entities")

    for item in entities[:5]:

        with st.expander(
            item["title"]
        ):

            st.json(
                item["entities"]
            )


    # =========================
    # KNOWLEDGE GRAPH
    # =========================

    with st.spinner(
        "Building knowledge graph..."
    ):

        kg = build_knowledge_graph(
            entities
        )

    st.success(
        "Knowledge Graph Built"
    )

    st.header("🕸️ Knowledge Graph")

    st.write(
        f"Nodes: {kg.number_of_nodes()}"
    )

    st.write(
        f"Edges: {kg.number_of_edges()}"
    )


    # =========================
    # GRAPH QUERY
    # =========================

    related_drugs = query_related_drugs(

        kg,

        user_query.lower()
    )

    st.subheader(
        "💊 Related Drugs from Graph"
    )

    if related_drugs:

        st.write(related_drugs)

    else:

        st.warning(
            "No related drugs found"
        )


    # =========================
    # DRUG RANKING
    # =========================

    ranked_drugs = rank_drugs(kg)

    st.header("🏆 Ranked Drug Candidates")

    for drug, score in ranked_drugs[:10]:

        st.write(
            f"{drug} → {score:.4f}"
        )


    # =========================
    # PATHWAY ANALYSIS
    # =========================

    with st.spinner(
        "Analyzing pathways..."
    ):

        pathways = pathway_analysis_agent(
            entities
        )

    st.success(
        "Pathway Analysis Complete"
    )

    st.header("🧬 Pathway Analysis")

    st.write(pathways)


    # =========================
    # DRUG MATCHING
    # =========================

    with st.spinner(
        "Matching candidate drugs..."
    ):

        drug_matches = drug_matching_agent(
            pathways
        )

    st.success(
        "Drug Matching Complete"
    )

    st.header("💉 Drug Matching")

    st.write(drug_matches)


    # =========================
    # HYPOTHESIS GENERATION
    # =========================

    with st.spinner(
        "Generating hypotheses..."
    ):

        hypotheses = hypothesis_agent(
            drug_matches
        )

    st.success(
        "Hypotheses Generated"
    )

    st.header("🧠 Hypotheses")

    st.write(hypotheses)


    # =========================
    # VALIDATION
    # =========================

    with st.spinner(
        "Validating biomedical evidence..."
    ):

        validated = validation_agent(

            hypotheses,

            retrieved_chunks
        )

    st.success(
        "Validation Complete"
    )

    st.header("✅ Validation")

    st.write(validated)


    # =========================
    # FINAL REPORT
    # =========================

    with st.spinner(
        "Generating final report..."
    ):

        final_report = report_agent(
            validated
        )

    st.success(
        "Final Report Generated"
    )

    st.header(
        "📄 Final Biomedical Report"
    )

    st.write(final_report)


    # =========================
    # SAVE REPORT
    # =========================

    with open(

        "final_report.txt",

        "w",

        encoding="utf-8"

    ) as f:

        f.write(final_report)

    st.download_button(

        label="⬇ Download Report",

        data=final_report,

        file_name="final_report.txt",

        mime="text/plain"
    )