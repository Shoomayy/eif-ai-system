from app.schemas.context import ContextRequest, ContextResponse


class ContextService:

    def __init__(self):
        self.current_context = ""

    def update(self, request: ContextRequest):

        self.current_context = request.message

        topic = request.message.split()[0] if request.message else ""

        return ContextResponse(
            current_context=self.current_context,
            extracted_topic=topic,
            stored=True,
        )


context_service = ContextService()