from typing import Callable, Dict, List, Any


class Node:
    def __init__(self, name: str, func: Callable[[Dict[str, Any]], Dict[str, Any]], deps: List[str] | None = None):
        self.name = name
        self.func = func
        self.deps = deps or []


class Workflow:
    def __init__(self, nodes: List[Node]):
        self.nodes = {n.name: n for n in nodes}
        self.state: Dict[str, Dict[str, Any]] = {}


class WorkflowEngine:
    def run(self, workflow: Workflow, initial_context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Very minimal graph executor.
        Executes nodes in insertion order once deps have produced results.
        Does NOT do complex cycles handling; keep examples simple.
        """
        context = dict(initial_context)
        for name, node in workflow.nodes.items():
            # gather inputs from dependencies
            for dep in node.deps:
                context[dep] = workflow.state.get(dep, {})
            result = node.func(context)
            workflow.state[name] = result
        return workflow.state
