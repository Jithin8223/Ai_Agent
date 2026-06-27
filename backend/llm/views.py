from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from .serializers import ChatSerializer
from .services.chat import ChatService


class ChatAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = ChatSerializer(data=request.data)

        if serializer.is_valid():

            message = serializer.validated_data["message"]

            ai = ChatService()

            answer = ai.ask(message)

            return Response(
                {
                    "success": True,
                    "response": answer,
                },
                status=status.HTTP_200_OK,
            )

        return Response(serializer.errors, status=400)