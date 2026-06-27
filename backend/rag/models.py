from django.db import models
from django.conf import settings


class Document(models.Model):
    FILE_TYPES = [
        ("pdf", "PDF"),
        ("docx", "DOCX"),
        ("txt", "TXT"),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="documents"
    )

    title = models.CharField(max_length=255)

    file = models.FileField(upload_to="documents/")

    file_type = models.CharField(
        max_length=10,
        choices=FILE_TYPES,
        default="pdf"
    )

    file_size = models.BigIntegerField(default=0)

    total_chunks = models.PositiveIntegerField(default=0)

    is_processed = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title