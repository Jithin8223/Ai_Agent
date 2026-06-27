from datetime import datetime

from .base import BaseTool


class DateTimeTool(BaseTool):

    name = "datetime"

    description = "Get current date and time."

    def run(self):

        now = datetime.now()

        return {
            "date": now.strftime("%Y-%m-%d"),
            "time": now.strftime("%H:%M:%S"),
        }