class ContentEngine:

    def process(self, idea: str):

        return {
            "tiktok_ideas": self.tiktok(idea),
            "instagram_posts": self.instagram(idea),
            "youtube_scripts": self.youtube(idea)
        }

    def tiktok(self, idea):
        return [
            f"Why {idea} is a money opportunity",
            f"How I would start {idea} in 24 hours",
            f"3 mistakes people make in {idea}"
        ]

    def instagram(self, idea):
        return [
            f"{idea} explained simply",
            f"Step-by-step guide to {idea}",
            f"Why {idea} is trending"
        ]

    def youtube(self, idea):
        return [
            f"Full breakdown of {idea}",
            f"How to build {idea} from zero",
            f"{idea} business model explained"
        ]