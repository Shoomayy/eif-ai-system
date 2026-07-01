from fastapi import APIRouter

from app.schemas.command import CommandRequest, CommandResponse
from app.services.command_service import command_service

router = APIRouter(prefix="/command", tags=["Command"])


@router.post("/run", response_model=CommandResponse)
def run_command(request: CommandRequest):
    return command_service.execute(request)