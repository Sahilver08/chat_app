from django.urls import path
from .views import send_message, chat_history

urlpatterns = [
    path('send/', send_message, name='send_message'),
    path('history/<int:conversation_id>/', chat_history, name='chat_history'),
]

