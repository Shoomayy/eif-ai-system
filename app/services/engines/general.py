class GeneralEngine:

    def run(self, request: str):

        return {
            "engine": "General AI",
            "result_type": "chat",
            "data": {
                "message": "Hello, how can I help you today?"
            },
            "next_step": "Wait for user input"
        }