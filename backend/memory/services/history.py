from memory.models import Message


class HistoryService:

    @staticmethod
    def get_history(conversation):

        return Message.objects.filter(
            conversation=conversation
        ).order_by("created_at")