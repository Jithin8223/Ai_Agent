from django.urls import path

from .views import (
    DocumentUploadAPIView,
    AskDocumentAPIView,
    DocumentListAPIView,
)

urlpatterns = [

    path(
        "upload/",
        DocumentUploadAPIView.as_view(),
        name="upload-document",
    ),

    path(
        "ask/",
        AskDocumentAPIView.as_view(),
        name="ask-document",
    ),

    path(
        "documents/",
        DocumentListAPIView.as_view(),
        name="documents",
    ),

]