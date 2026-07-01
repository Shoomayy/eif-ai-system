class MemoryStore:

    def __init__(self):
        self.memory = []

    def add(self, input_text: str, output: dict):

        self.memory.append({
            "input": input_text,
            "output": output
        })

    def get_all(self):
        return self.memory

    def last(self):
        return self.memory[-1] if self.memory else None