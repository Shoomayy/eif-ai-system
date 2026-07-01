from app.schemas.session import SessionRequest, SessionResponse


class SessionService:

    def __init__(self):
        self.sessions = {}

    def update(self, request: SessionRequest):

        if request.session_id not in self.sessions:
            self.sessions[request.session_id] = []

        self.sessions[request.session_id].append(request.message)

        return SessionResponse(
            session_id=request.session_id,
            messages=self.sessions[request.session_id],
            status="active",
        )


session_service = SessionService()