import re

from tools.manager import ToolManager


class AgentTools:

    def __init__(self):
        self.manager = ToolManager()

    def execute(self, tool, message):

        if tool == "calculator":

            expression = message.lower()

            for word in [
                "calculate",
                "what is",
                "solve",
                "answer",
                "equals",
            ]:
                expression = expression.replace(word, "")

            expression = expression.replace("?", "").strip()

            expression = re.sub(
                r"[^0-9+\-*/().% ]",
                "",
                expression,
            )

            return self.manager.execute(
                "calculator",
                expression,
            )

        return None