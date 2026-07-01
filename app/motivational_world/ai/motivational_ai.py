from app.motivational_world.ai.trend_engine import TrendEngine
from app.motivational_world.ai.content_generator import ContentGenerator
from app.motivational_world.ai.post_queue import PostQueue


class MotivationalAI:

    def __init__(self):

        self.trend_engine = TrendEngine()
        self.generator = ContentGenerator()
        self.queue = PostQueue()

    def run(self):

        trends = self.trend_engine.get_trends()

        generated = []

        for t in trends:

            content = self.generator.generate(t)

            self.queue.add_post(content)

            generated.append(content)

        return {
            "trends": trends,
            "generated_content": generated,
            "queue": self.queue.get_all(),
            "status": "ready_for_posting"
        }