from typing import Dict, Any


def planner_node(context: Dict[str, Any]) -> Dict[str, Any]:
    topic = context.get("topic", "unknown topic")
    return {
        "plan": [
            f"Intro to {topic}",
            f"Main considerations for {topic}",
            f"Summary of {topic}",
        ]
    }


def worker_node(context: Dict[str, Any]) -> Dict[str, Any]:
    plan = context.get("planner", {}).get("plan", [])
    content = "\n\n".join(f"Section: {item}" for item in plan)
    return {"draft": content}


def reviewer_node(context: Dict[str, Any]) -> Dict[str, Any]:
    draft = context.get("worker", {}).get("draft", "")
    # Very naive review, just labels it as "needs_human_review".
    return {"draft": draft, "verdict": "needs_human_review"}
