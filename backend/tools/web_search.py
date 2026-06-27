from .base import BaseTool


class WebSearchTool(BaseTool):

    name = "web_search"

    description = "Search the web."

    def run(self, query):

        return {
            "success": True,
            "query": query,
            "message": "Web search integration coming next.",
        }