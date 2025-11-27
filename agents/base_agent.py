class BaseAgent:
    def execute(self, task_data: dict) -> dict:
        raise NotImplementedError("Subclasses must implement this method")
