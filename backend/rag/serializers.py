from rest_framework import serializers
from .models import Document


class DocumentUploadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Document
        fields = [
            "id",
            "title",
            "file",
            "file_type",
            "file_size",
            "is_processed",
            "created_at",
        ]
        read_only_fields = [
            "id",
            "file_type",
            "file_size",
            "is_processed",
            "created_at",
        ]

    def create(self, validated_data):
        uploaded_file = validated_data["file"]

        validated_data["file_type"] = uploaded_file.name.split(".")[-1].lower()
        validated_data["file_size"] = uploaded_file.size

        return super().create(validated_data)


class DocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Document
        fields = "__all__"


# ✅ Add this class
class QuerySerializer(serializers.Serializer):
    question = serializers.CharField()
    document_id = serializers.IntegerField(required=False)