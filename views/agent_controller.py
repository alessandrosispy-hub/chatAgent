import json
from django.http import JsonResponse
from django.views import View
from services.orchestrator import Orchestrator


class AgentController(View):
    def post(self, request, *args, **kwargs):
        try:
            data = json.loads(request.body)
        except Exception as e:
            return JsonResponse({"error": "Invalid JSON"}, status=400)

        orchestrator = Orchestrator()
        result = orchestrator.process_task(data)
        return JsonResponse(result, status=200)
