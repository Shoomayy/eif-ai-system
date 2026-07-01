class EventSystem:

    def __init__(self):
        self.events = []

    # -------------------------
    # PUSH EVENT (GLOBAL SYSTEM SIGNAL)
    # -------------------------
    def emit(self, event_type: str, data: dict):

        event = {
            "type": event_type,
            "data": data
        }

        self.events.append(event)

        return event

    # -------------------------
    # GET EVENTS (SYSTEM HISTORY)
    # -------------------------
    def get_events(self):

        return self.events

    # -------------------------
    # FILTER EVENTS BY TYPE
    # -------------------------
    def filter(self, event_type: str):

        return [
            e for e in self.events
            if e["type"] == event_type
        ]