import random


def generate_queries(n=200):

    queries = []

    for i in range(n):

        r = random.random()

        if r < 0.55:
            query_type = "simple"
        elif r < 0.80:
            query_type = "complex"
        else:
            query_type = "tool"

        queries.append({
            "query": f"query_{i}",
            "complexity": random.random(),
            "tool": query_type == "tool"
        })

    return queries