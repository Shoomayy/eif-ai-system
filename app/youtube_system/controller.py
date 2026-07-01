from app.youtube_system.autopilot import YouTubeAutopilot
from app.youtube_system.upload.youtube_real_uploader import YouTubeRealUploader
from app.youtube_system.safety_guard import SafetyGuard


class YouTubeController:

    def __init__(self):

        self.ai = YouTubeAutopilot()
        self.uploader = YouTubeRealUploader()
        self.guard = SafetyGuard()

    def run(self):

        # 🧠 SAFE AUTOPILOT EXECUTION
        data = self.guard.safe_execute(
            lambda: self.ai.run(),
            fallback={"status": "ai_failed"}
        )

        trends = data.get("trends", [])
        top_video = data.get("top_video", {})

        # 🚀 SAFE UPLOAD
        upload_result = self.guard.safe_execute(
            lambda: self.uploader.upload(top_video),
            fallback={"status": "upload_failed"}
        )

        return {
            "status": "FULL AUTOPILOT STABLE MODE",

            "trends": trends,

            "top_video": {
                "topic": top_video.get("topic"),
                "title": top_video.get("title"),
                "hook": top_video.get("hook"),
                "viral_score": top_video.get("viral_score")
            },

            "upload": upload_result
        }