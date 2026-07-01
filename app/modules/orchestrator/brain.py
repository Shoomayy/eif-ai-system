from app.modules.router.router import Router


class Brain:

    def __init__(self):
        self.router = Router()

    def process(self, request: str):

        result = self.router.route(request)

        return {
            "request": request,
            "engine": result["engine"],
            "result_type": result["result_type"],
            "data": result["data"],
            "next_step": result["next_step"]
        }