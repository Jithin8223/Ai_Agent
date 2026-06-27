from memory.models import Conversation


class ConversationService:

    @staticmethod
    def create(user, title):

        return Conversation.objects.create(
            user=user,
            title=title,
        )

    @staticmethod
    def get(user, conversation_id):

        return Conversation.objects.get(
            id=conversation_id,
            user=user,
        )