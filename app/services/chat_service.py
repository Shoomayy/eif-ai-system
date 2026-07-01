from app.schemas.chat import ChatRequest, ChatResponse
from app.schemas.command import CommandRequest
from app.services.command_service import command_service


class ChatService:

    def chat(self, request: ChatRequest):

        command = command_service.execute(
            CommandRequest(command=request.message)
        )

        return ChatResponse(
            user_message=request.message,
            engines_used=command.selected_engines,
            response=command.result,
        )


chat_service = ChatService()