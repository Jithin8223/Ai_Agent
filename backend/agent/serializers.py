from rest_framework import serializers


class AgentSerializer(serializers.Serializer):

    message = serializers.CharField()