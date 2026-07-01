from app.schemas.command import CommandRequest, CommandResponse
from app.services.router_service import router_service
from app.schemas.router import RouterRequest


class CommandService:

    def execute(self, request: CommandRequest):

        routing = router_service.route(
            RouterRequest(request=request.command)
        )

        return CommandResponse(
            command=request.command,
            selected_engines=routing.selected_engines,
            workflow="Enterprise Workflow",
            result=f"EIF executed the request using {', '.join(routing.selected_engines)}.",
        )


command_service = CommandService()