import uvicorn
import os
import sys

# 🧠 FORCE PROJECT ROOT INTO PATH
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

class ServerRunner:

    def __init__(self):

        self.app_path = "main:app"

    def run(self):

        uvicorn.run(
            self.app_path,
            host="0.0.0.0",
            port=8000,
            reload=True
        )


if __name__ == "__main__":

    ServerRunner().run()