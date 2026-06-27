from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Document
from .serializers import (
    DocumentUploadSerializer,
    QuerySerializer,
)

from .services.pipeline import RAGPipeline


class DocumentUploadAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = DocumentUploadSerializer(data=request.data)

        if serializer.is_valid():

            document = serializer.save(
                user=request.user,
                filename=request.FILES["file"].name,
            )

            document.status = "PROCESSING"
            document.save()

            try:

                pipeline = RAGPipeline()

                total_chunks = pipeline.process(
                    document.file.path
                )

                document.status = "COMPLETED"
                document.save()

                return Response(
                    {
                        "success": True,
                        "message": "Document processed successfully.",
                        "document_id": document.id,
                        "chunks": total_chunks,
                    },
                    status=status.HTTP_201_CREATED,
                )

            except Exception as e:

                document.status = "FAILED"
                document.save()

                return Response(
                    {
                        "success": False,
                        "error": str(e),
                    },
                    status=status.HTTP_500_INTERNAL_SERVER_ERROR,
                )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST,
        )


class AskDocumentAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = QuerySerializer(data=request.data)

        if serializer.is_valid():

            question = serializer.validated_data["question"]

            pipeline = RAGPipeline()

            result = pipeline.query(question)

            return Response(
                {
                    "success": True,
                    "question": question,
                    "answer": result["answer"],
                    "chunks_used": result["sources"],
                },
                status=status.HTTP_200_OK,
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST,
        )


class DocumentListAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        documents = Document.objects.filter(
            user=request.user
        )

        serializer = DocumentUploadSerializer(
            documents,
            many=True,
        )

        return Response(serializer.data)