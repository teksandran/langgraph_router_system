from router.models import run_model
from router.policy import choose_model
from router.cache import get, put


class Router:

    def route(self, context):

        query = context["query"]

        # check cache first
        cached = get(query)
        if cached:
            return {
                "model": "CACHE",
                "latency": 20,
                "cost": 0,
                "error": False
            }

        model_name = choose_model(context)

        result = run_model(model_name)

        # fallback if strong fails
        if result["error"] and model_name == "STRONG":

            fallback = run_model("FAST")
            fallback["fallback"] = True
            result = fallback

        put(query, result)

        return result