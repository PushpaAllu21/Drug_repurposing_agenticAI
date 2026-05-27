import requests
import xml.etree.ElementTree as ET
import time


def fetch_papers(query, limit=5):

    search_url = (
        "https://eutils.ncbi.nlm.nih.gov/"
        "entrez/eutils/esearch.fcgi"
    )

    search_params = {
        "db": "pubmed",
        "term": query,
        "retmode": "json",
        "retmax": limit
    }

    try:

        response = requests.get(
            search_url,
            params=search_params,
            timeout=20
        )

        data = response.json()

    except Exception as e:

        print("Search API failed")
        print(e)

        return []

    ids = data.get(
        "esearchresult",
        {}
    ).get(
        "idlist",
        []
    )

    if not ids:

        print("No papers found")

        return []

    papers = []

    for pmid in ids:

        try:

            summary_url = (
                "https://eutils.ncbi.nlm.nih.gov/"
                "entrez/eutils/esummary.fcgi"
            )

            summary_params = {
                "db": "pubmed",
                "id": pmid,
                "retmode": "json"
            }

            summary_response = requests.get(
                summary_url,
                params=summary_params,
                timeout=20
            )

            summary_data = summary_response.json()

            result = summary_data.get(
                "result",
                {}
            ).get(
                pmid,
                {}
            )

            title = result.get(
                "title",
                ""
            )

            journal = result.get(
                "fulljournalname",
                ""
            )

            pubdate = result.get(
                "pubdate",
                ""
            )

        
            abstract_url = (
                "https://eutils.ncbi.nlm.nih.gov/"
                "entrez/eutils/efetch.fcgi"
            )

            abstract_params = {
                "db": "pubmed",
                "id": pmid,
                "retmode": "xml"
            }

            try:

                abstract_response = requests.get(
                    abstract_url,
                    params=abstract_params,
                    timeout=20
                )

                root = ET.fromstring(
                    abstract_response.text
                )

                abstract_nodes = root.findall(
                    ".//AbstractText"
                )

                abstract_text = " ".join([
                    node.text
                    for node in abstract_nodes
                    if node.text
                ])

                if not abstract_text:
                    abstract_text = title

            except Exception as e:

                print(
                    f"Abstract fetch failed for PMID {pmid}"
                )

                abstract_text = title

            
            # STORE PAPER
           
            papers.append({
                "pmid": pmid,
                "title": title,
                "abstract": abstract_text,
                "journal": journal,
                "year": pubdate,
                "url": (
                    f"https://pubmed.ncbi.nlm.nih.gov/"
                    f"{pmid}/"
                )
            })

            print(f"Fetched PMID: {pmid}")

            # Prevent PubMed throttling
            time.sleep(1)

        except Exception as e:

            print(
                f"Failed processing PMID {pmid}"
            )

            print(e)

            continue

    print(f"Total papers fetched: {len(papers)}")

    return papers