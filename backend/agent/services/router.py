class AgentRouter:

    def route(self, message):

        text = message.lower()

        math_keywords = [
            "calculate",
            "solve",
            "add",
            "subtract",
            "multiply",
            "divide",
        ]

        if any(word in text for word in math_keywords):
            return "calculator"

        if any(op in text for op in ["+", "-", "*", "/", "%", "**"]):
            return "calculator"

        if "python" in text:
            return "python"

        if any(word in text for word in [
            "pdf",
            "document",
            "file",
        ]):
            return "rag"

        return "llm"