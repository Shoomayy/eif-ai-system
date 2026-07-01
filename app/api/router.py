from fastapi import APIRouter

from app.schemas.router import RouterRequest, RouterResponse
from app.services.router_service import router_service

router = APIRouter(prefix="/router", tags=["Router"])


@router.post("/route", response_model=RouterResponse)
def route_request(request: RouterRequest):
    return router_service.route(request)