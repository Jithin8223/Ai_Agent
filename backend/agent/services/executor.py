from llm.services.chat import ChatService
from rag.services.pipeline import RAGPipeline

from .tools import AgentTools


class Executor:

    def __init__(self):

        self.llm = ChatService()

        self.rag = RAGPipeline()

        self.tools = AgentTools()

    def execute(
        self,
        route,
        message,
    ):

        if route == "llm":
            return {
                "answer": self.llm.ask(message)
            }

        if route == "rag":
            return self.rag.query(message)

        result = self.tools.execute(
            route,
            message,
        )

        if result:
            return result

        return {
            "answer": "No suitable tool found."
        }