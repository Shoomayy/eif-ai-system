class PostQueue:

    def __init__(self):
        self.queue = []

    def add_post(self, content):

        self.queue.append(content)

    def get_all(self):

        return self.queue