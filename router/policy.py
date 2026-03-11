"""
Routing decision logic
"""


def choose_model(context):

    if context.get("tool"):
        return "TOOL"

    complexity = context.get("complexity", 0)

    if complexity > 0.7:
        return "STRONG"

    return "FAST"