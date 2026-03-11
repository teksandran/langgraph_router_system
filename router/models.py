import random

FAST_MODEL = {
    "name": "FAST",
    "latency": 400,
    "cost": 0.2
}

STRONG_MODEL = {
    "name": "STRONG",
    "latency": 1600,
    "cost": 1.5
}

TOOL_MODEL = {
    "name": "TOOL",
    "latency": 1200,
    "cost": 1.0
}

MODEL_REGISTRY = {
    "FAST": FAST_MODEL,
    "STRONG": STRONG_MODEL,
    "TOOL": TOOL_MODEL
}


def get_model(model_name):
    return MODEL_REGISTRY[model_name]


def run_model(model_name):

    profile = get_model(model_name)

    latency = max(100, int(random.gauss(profile["latency"], 100)))

    # simulate failure for strong model
    if model_name == "STRONG" and random.random() < 0.10:
        return {
            "model": model_name,
            "latency": latency,
            "cost": profile["cost"],
            "error": True
        }

    return {
        "model": model_name,
        "latency": latency,
        "cost": profile["cost"],
        "error": False
    }