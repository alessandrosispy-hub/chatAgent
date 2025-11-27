from agents.multi_task_agent import MultiTaskAgent
from models.agent_log import AgentLog


class Orchestrator:
    def __init__(self):
        # Em um cenário com injeção de dependências, o agente seria injetado
        self.multi_task_agent = MultiTaskAgent()

    def process_task(self, task_data: dict) -> dict:
        # Loga a interação inicial
        AgentLog.log_interaction(task_data, "received")

        result = self.multi_task_agent.execute(task_data)

        # Loga o resultado do processamento
        AgentLog.log_interaction(result, "processed")

        return result
