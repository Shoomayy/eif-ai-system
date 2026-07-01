from fastapi import APIRouter
from app.money_system.money_engine import MoneyEngine
from app.content_system.content_engine import ContentEngine

router = APIRouter()

money_engine = MoneyEngine()
content_engine = ContentEngine()


# 💰 MONEY ENDPOINT
@router.post("/money")
def money(request: dict):

    idea = request.get("request")

    return money_engine.process(idea)


# 📲 CONTENT ENDPOINT
@router.post("/content")
def content(request: dict):

    idea = request.get("request")

    return content_engine.process(idea)