from app.schemas.learning import (
    LearningRequest,
    LearningResponse,
    LearningListResponse,
    LearningRecord,
)


class LearningService:

    def __init__(self):
        self.learning = []
        self.next_id = 1

    def learn(self, request: LearningRequest):

        record = LearningRecord(
            id=self.next_id,
            lesson=request.lesson,
            outcome=request.outcome,
        )

        self.learning.append(record)
        self.next_id += 1

        return LearningResponse(
            status="learned",
            learning=record,
        )

    def list(self):

        return LearningListResponse(
            learning=self.learning,
        )


learning_service = LearningService()