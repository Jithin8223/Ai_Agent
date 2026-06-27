from django.urls import path

from .views import (
    ConversationListAPIView,
    ConversationCreateAPIView,
    ConversationDetailAPIView,
    MessageCreateAPIView,
)

urlpatterns = [

    path(
        "conversations/",
        ConversationListAPIView.as_view(),
        name="conversation-list",
    ),

    path(
        "conversations/create/",
        ConversationCreateAPIView.as_view(),
        name="conversation-create",
    ),

    path(
        "conversations/<int:pk>/",
        ConversationDetailAPIView.as_view(),
        name="conversation-detail",
    ),

    path(
        "conversations/<int:conversation_id>/messages/",
        MessageCreateAPIView.as_view(),
        name="message-create",
    ),

]