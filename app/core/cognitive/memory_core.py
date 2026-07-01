class MemoryCore:
    """
    Simple in-memory storage for EIF cognitive context.
    """

    def __init__(self):
        self.store = {}

    def save(self, session_id: str, data: dict):
        if session_id not in self.store:
            self.store[session_id] = []

        self.store[session_id].append(data)

    def get(self, session_id: str):
        return self.store.get(session_id, [])

    def clear(self, session_id: str):
        self.store[session_id] = []