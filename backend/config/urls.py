from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    # Admin
    path("admin/", admin.site.urls),

    # Authentication
    path("api/auth/", include("authentication.urls")),

    # AI Agent
    path("api/agent/", include("agent.urls")),

    # LLM
    path("api/llm/", include("llm.urls")),

    # RAG
    path("api/rag/", include("rag.urls")),

    # Memory
    path("api/memory/", include("memory.urls")),

    # Common APIs
    path("api/", include("api.urls")),
]

# Serve media files during development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)