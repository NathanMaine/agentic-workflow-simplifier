from .engine import Node, Workflow, WorkflowEngine
from .nodes import planner_node, worker_node, reviewer_node


def create_report_workflow() -> Workflow:
    nodes = [
        Node(name="planner", func=planner_node),
        Node(name="worker", func=worker_node, deps=["planner"]),
        Node(name="reviewer", func=reviewer_node, deps=["planner", "worker"]),
    ]
    return Workflow(nodes)


def run_example(topic: str) -> dict:
    engine = WorkflowEngine()
    wf = create_report_workflow()
    return engine.run(wf, {"topic": topic})
