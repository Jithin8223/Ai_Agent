from .base import BaseTool


class PythonExecutorTool(BaseTool):

    name = "python"

    description = "Execute simple Python code."

    def run(self, code):

        namespace = {}

        try:

            exec(code, {}, namespace)

            return {
                "success": True,
                "variables": namespace,
            }

        except Exception as e:

            return {
                "success": False,
                "error": str(e),
            }