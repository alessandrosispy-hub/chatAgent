from agents.multi_task_agent import MultiTaskAgent
from services.orchestrator import Orchestrator


class Container:
    def __init__(self):
        self._instances = {}

    def get_orchestrator(self) -> Orchestrator:
        if "orchestrator" not in self._instances:
            self._instances["orchestrator"] = Orchestrator()
        return self._instances["orchestrator"]

    def get_multi_task_agent(self) -> MultiTaskAgent:
        if "multi_task_agent" not in self._instances:
            self._instances["multi_task_agent"] = MultiTaskAgent()
        return self._instances["multi_task_agent"]


# Instância singleton do container que pode ser importada em outros módulos
container = Container()
