from .registry import TOOLS


class ToolManager:

    def execute(self, tool_name, *args):

        tool = TOOLS.get(tool_name)

        if tool is None:
            return {
                "success": False,
                "error": "Tool not found.",
            }

        return tool.run(*args)