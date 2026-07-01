class MotivationalWorld:

    def generate(self, topic: str):

        return {
            "quotes": self.quotes(topic),
            "shorts": self.shorts(topic),
            "scripts": self.scripts(topic)
        }

    def quotes(self, topic):
        return [
            f"Discipline beats motivation in {topic}",
            f"Most people fail because they don’t start {topic}",
            f"Consistency wins in {topic}"
        ]

    def shorts(self, topic):
        return [
            f"Why {topic} changes your life",
            f"The truth about success in {topic}",
            f"Stop wasting time, start {topic}"
        ]

    def scripts(self, topic):
        return [
            f"Hook: You are failing because of {topic}",
            f"Story: I used {topic} to change everything",
            f"Lesson: This is what {topic} teaches you"
        ]