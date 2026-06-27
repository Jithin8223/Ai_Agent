from .calculator import CalculatorTool
from .python_executor import PythonExecutorTool
from .file_reader import FileReaderTool
from .datetime_tool import DateTimeTool
from .web_search import WebSearchTool
from .image_tool import ImageTool


TOOLS = {
    "calculator": CalculatorTool(),
    "python": PythonExecutorTool(),
    "file_reader": FileReaderTool(),
    "datetime": DateTimeTool(),
    "web_search": WebSearchTool(),
    "image": ImageTool(),
}