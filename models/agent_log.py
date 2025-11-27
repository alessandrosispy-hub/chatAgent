from django.db import models


class AgentLog(models.Model):
    timestamp = models.DateTimeField(auto_now_add=True)
    data = models.TextField()
    status = models.CharField(max_length=50)

    @classmethod
    def log_interaction(cls, data: dict, status: str):
        # Serializa o dicionário para string simples. Em produção, uso de JSON seria ideal.
        data_str = str(data)
        cls.objects.create(data=data_str, status=status)

    def __str__(self):
        return f"Log({self.timestamp}, {self.status})"
