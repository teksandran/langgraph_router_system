from router.router import Router


def test_simple_queries_route_fast():

    router = Router()

    queries = [
        {"query": f"simple_{i}", "complexity": 0.2, "tool": False}
        for i in range(50)
    ]

    fast_count = 0

    for q in queries:

        result = router.route(q)

        if result["model"] == "FAST":
            fast_count += 1

    assert fast_count / len(queries) >= 0.8


def test_tool_queries_route_tool():

    router = Router()

    query = {
        "query": "get_order_status",
        "complexity": 0.4,
        "tool": True
    }

    result = router.route(query)

    assert result["model"] == "TOOL"