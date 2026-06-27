from .base import BaseTool


class ImageTool(BaseTool):

    name = "image"

    description = "Image analysis."

    def run(self, image_path):

        return {
            "success": True,
            "message": f"Image received: {image_path}",
        }