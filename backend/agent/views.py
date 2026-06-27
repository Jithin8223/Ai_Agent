from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .serializers import AgentSerializer
from .services.agent import Agent


class ChatAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = AgentSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST,
            )

        message = serializer.validated_data["message"]

        agent = Agent()

        result = agent.run(message)

        return Response(
            {
                "success": True,
                "response": result,
            },
            status=status.HTTP_200_OK,
        )