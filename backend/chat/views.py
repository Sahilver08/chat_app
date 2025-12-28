from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.models import User

from .models import *
from .serializers import *
from .services import generate_bot_response
# Create your views here.


@api_view(['POST'])
def send_message(request):

    user_message = request.data.get('message')
    user_id = request.data.get('user_id')
    conversation_id = request.data.get('conversation_id')

    try:
        user = User.objects.get(id=user_id)
    except User.DoesNotExist:
        return Response(
            {"error": "Invalid user_id"},
            status=status.HTTP_400_BAD_REQUEST
        )

    if not user_message or not user_id:
        return Response({'error': 'Message and user_id are required.'}, status=status.HTTP_400_BAD_REQUEST)

    # Create or get conversation

    if conversation_id:
        try:
            conversation = Conversation.objects.get(id=conversation_id)
        except Conversation.DoesNotExist:
            return Response({'error': 'Conversation not found.'}, status=status.HTTP_404_NOT_FOUND)
    else:
        conversation = Conversation.objects.create(user=user)

    # Save user message

    Message.objects.create(
        conversation=conversation,
        sender='user',
        content=user_message
    )

    # Generate bot response

    bot_response = generate_bot_response(user_message)

    # Save bot message

    Message.objects.create(
        conversation=conversation,
        sender='bot',
        content=bot_response
    )

    serializer = ConversationSerializer(conversation)

    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['GET'])
def chat_history(request, conversation_id):
    try:
        conversation = Conversation.objects.get(id=conversation_id)
    except Conversation.DoesNotExist:
        return Response({'error': 'Conversation not found.'}, status=status.HTTP_404_NOT_FOUND)

    serializer = ConversationSerializer(conversation)
    return Response(serializer.data, status=status.HTTP_200_OK)
