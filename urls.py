from django.urls import path
from views.agent_controller import AgentController

urlpatterns = [
    path('api/agent/task/', AgentController.as_view(), name='agent_task'),
]
