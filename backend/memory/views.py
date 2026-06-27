from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Conversation, Message
from .serializers import (
    ConversationSerializer,
    CreateConversationSerializer,
    CreateMessageSerializer,
)


class ConversationListAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        conversations = Conversation.objects.filter(
            user=request.user
        )

        serializer = ConversationSerializer(
            conversations,
            many=True
        )

        return Response(serializer.data)


class ConversationCreateAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = CreateConversationSerializer(
            data=request.data
        )

        if serializer.is_valid():

            conversation = serializer.save(
                user=request.user
            )

            return Response(
                ConversationSerializer(conversation).data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class ConversationDetailAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request, pk):

        conversation = Conversation.objects.get(
            id=pk,
            user=request.user
        )

        serializer = ConversationSerializer(
            conversation
        )

        return Response(serializer.data)


class MessageCreateAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request, conversation_id):

        conversation = Conversation.objects.get(
            id=conversation_id,
            user=request.user
        )

        serializer = CreateMessageSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save(
                conversation=conversation
            )

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )