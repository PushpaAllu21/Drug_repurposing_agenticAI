from neo4j import GraphDatabase


class Neo4jGraph:

    def __init__(self):

        self.driver = GraphDatabase.driver(
            "bolt://localhost:7687",
            auth=("neo4j", "password")
        )

    def close(self):

        self.driver.close()

    def add_relationship(

        self,

        node1,
        type1,

        relation,

        node2,
        type2
    ):

        query = f"""
        MERGE (a:{type1} {{name:$node1}})
        MERGE (b:{type2} {{name:$node2}})
        MERGE (a)-[:{relation}]->(b)
        """

        with self.driver.session() as session:

            session.run(

                query,

                node1=node1,
                node2=node2
            )