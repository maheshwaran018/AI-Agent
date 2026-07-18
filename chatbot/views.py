from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .ai_service import get_agent_response

def index(request):
    return render(request, 'chatbot/index.html')

@csrf_exempt
def chat_view(request):
    # ... keep your existing logic here ...
    if request.method == "POST":
        data = json.loads(request.body)
        user_input = data.get("message")
        thread_id = data.get("thread_id", "default_user")
        
        # Get response from our AI Service
        bot_response = get_agent_response(user_input, thread_id)
        
        return JsonResponse({"response": bot_response})
    
    return JsonResponse({"error": "Only POST requests allowed"}, status=405)