from memory.models import Conversation, Message


class ChatMemory:

    @staticmethod
    def add_message(conversation, role, content):

        return Message.objects.create(
            conversation=conversation,
            role=role,
            content=content,
        )