from django.urls import path
from .views import chatbot_page, tourist_chatbot

urlpatterns = [
    path('', chatbot_page, name='chatbot_page'),
    path('ask/', tourist_chatbot, name='chatbot'),
]
