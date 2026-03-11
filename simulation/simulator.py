from router import Router
from simulation.generator import generate_queries


def percentile(values, p):
    values = sorted(values)
    index = int(len(values) * p / 100)
    return values[index]


def run_simulation(query_count=200):

    router = Router()

    queries = generate_queries(query_count)

    latencies = []
    total_cost = 0

    model_usage = {
        "FAST": 0,
        "STRONG": 0,
        "TOOL": 0
    }

    for q in queries:

        result = router.route(q)

        if result["model"] != "CACHE":
            model_usage[result["model"]] += 1

        latencies.append(result["latency"])
        total_cost += result["cost"]

    report = {
        "queries": len(queries),
        "total_cost": round(total_cost, 2),
        "p95_latency": percentile(latencies, 95),
        "model_usage": model_usage
    }

    return report


def print_report(report):

    print("\nSimulation Results")
    print("------------------")

    print("Queries:", report["queries"])
    print("Total Cost:", report["total_cost"])
    print("P95 Latency:", report["p95_latency"])
    print("Model Usage:", report["model_usage"])