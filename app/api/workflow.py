from fastapi import APIRouter

from app.schemas.workflow import WorkflowRequest, WorkflowResponse
from app.services.workflow_service import workflow_service

router = APIRouter(prefix="/workflow", tags=["Workflow"])


@router.post("/run", response_model=WorkflowResponse)
def run_workflow(request: WorkflowRequest):
    return workflow_service.run(request)