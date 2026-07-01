from app.youtube_system.learning.viral_memory import ViralMemory

memory = ViralMemory()


class YouTubeUploader:

    def upload(self, video):

        topic = video["topic"]
        score = video["viral_score"]

        # 🧠 STORE REAL PERFORMANCE
        memory.record(topic, score)

        return {
            "status": "uploaded (SIMULATED)",
            "title": video["title"],
            "viral_score_logged": score,
            "link": "https://youtube.com/shorts/demo"
        }