from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings
import json
import requests
import traceback

def chatbot_page(request):
    return render(request, 'chatbot.html')

@csrf_exempt
def tourist_chatbot(request):
    if request.method == 'GET':
        return render(request, 'chatbot.html')

    if request.method != 'POST':
        return JsonResponse({'error': 'Методот не е дозволен'}, status=405)

    try:
        data = json.loads(request.body)
        user_message = data.get('message')

        if not user_message:
            return JsonResponse({'error': 'Празна порака'}, status=400)


        gemini_response = requests.post(
            "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent",
            headers={
                "Content-Type": "application/json",
                "X-goog-api-key": settings.GEMINI_API_KEY
            },
            json={
                "contents": [
                    {
                        "parts": [
                            {"text": user_message}
                        ]
                    }
                ]
            }
        )

        if gemini_response.status_code == 200:
            reply = gemini_response.json()["candidates"][0]["content"]["parts"][0]["text"]
            return JsonResponse({'reply': reply})
        else:
            return JsonResponse({'error': gemini_response.text}, status=gemini_response.status_code)

    except Exception as e:
        print("ERROR:", str(e))
        traceback.print_exc()
        return JsonResponse({'error': str(e)}, status=500)
