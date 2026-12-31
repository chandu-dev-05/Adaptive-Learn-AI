
import os
from graphlib import TopologicalSorter
from data import CONCEPTS

BY_ID = {c["id"]: c for c in CONCEPTS}
PASS = 70

SUBJECTS = sorted(set(c["subject"] for c in CONCEPTS))

def load_graph():
    """Return concept prerequisites from data.py or Neo4j."""
    local = {c["id"]: c["pre"] for c in CONCEPTS}
    uri = os.getenv("NEO4J_URI")

    if not uri:
        return local

    from neo4j import GraphDatabase

    auth = (
        os.getenv("NEO4J_USER", "neo4j"),
        os.environ["NEO4J_PASSWORD"]
    )

    with GraphDatabase.driver(uri, auth=auth) as driver:
        with driver.session() as session:
            for cid, prerequisites in local.items():
                session.run(
                    "MERGE (c:Concept {id:$id}) SET c.name=$name",
                    id=cid,
                    name=BY_ID[cid]["name"]
                )

                for prerequisite in prerequisites:
                    session.run(
                        "MERGE (a:Concept {id:$p}) "
                        "MERGE (b:Concept {id:$c}) "
                        "MERGE (a)-[:PREREQUISITE_OF]->(b)",
                        p=prerequisite,
                        c=cid
                    )

            rows = session.run(
                "MATCH (c:Concept) "
                "OPTIONAL MATCH (p)-[:PREREQUISITE_OF]->(c) "
                "RETURN c.id AS id, collect(p.id) AS pre"
            )

            return {row["id"]: row["pre"] for row in rows}


GRAPH = load_graph()


def subjects():
    return SUBJECTS


def targets(subject):
    """Return all concepts belonging to the selected subject."""
    return [
        c["id"]
        for c in CONCEPTS
        if c["subject"].lower() == subject.lower()
    ]


def required(subject):
    """Include subject concepts and their prerequisites."""
    need = set()
    stack = targets(subject)

    while stack:
        node = stack.pop()

        if node not in need:
            need.add(node)
            stack.extend(GRAPH[node])

    return list(
        TopologicalSorter({
            node: GRAPH[node]
            for node in sorted(need)
        }).static_order()
    )


def learning_path(subject, scores):
    path = []

    for cid in required(subject):
        score = scores.get(cid)

        if score is not None and score >= PASS:
            status = "mastered"

        elif all(scores.get(p, 0) >= PASS for p in GRAPH[cid]):
            status = "revise" if score is not None else "ready"

        else:
            status = "locked"

        concept = BY_ID[cid]

        path.append({
            "id": cid,
            "name": concept["name"],
            "subject": concept["subject"],
            "status": status,
            "score": score,
            "pre": [
                BY_ID[p]["name"]
                for p in GRAPH[cid]
            ],
            "notes": concept["notes"],
            "video": concept["video"],
            "task": concept["task"]
        })

    return path
