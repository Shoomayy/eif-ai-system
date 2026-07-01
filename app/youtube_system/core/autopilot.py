from app.core.cognitive.cognitive_engine import CognitiveEngine

from app.money_system.money_engine import MoneyEngine
from app.youtube_system.money.optimizer import MoneyOptimizer

from app.youtube_system.analysis.engine import ViralEngine
from app.youtube_system.content.content_engine import ContentEngine

from app.youtube_system.video.ffmpeg_engine import FFmpegEngine
from app.youtube_system.voice.voice_engine import VoiceEngine
from app.youtube_system.video.subtitle_engine import SubtitleEngine

from app.youtube_system.upload.real_uploader import YouTubeRealUploader
from app.youtube_system.upload.channel_router import ChannelRouter

from app.youtube_system.learning.self_learning import SelfLearning
from app.youtube_system.learning.youtube_feedback import YouTubeFeedback
from app.youtube_system.learning.youtube_analytics import YouTubeAnalytics


class AutoPilot:

    def __init__(self):

        # 🧠 CORE BRAIN
        self.brain = CognitiveEngine()

        # 💰 MONEY SYSTEM
        self.money = MoneyEngine()
        self.optimizer = MoneyOptimizer()

        # 📺 VIRAL ENGINE
        self.viral = ViralEngine()

        # 📲 CONTENT ENGINE
        self.content = ContentEngine()

        # 🎥 VIDEO ENGINE
        self.renderer = FFmpegEngine()

        # 🎙️ VOICE ENGINE
        self.voice = VoiceEngine()

        # 📝 SUBTITLE ENGINE
        self.subtitles = SubtitleEngine()

        # 📺 CHANNEL ROUTER
        self.channels = ChannelRouter()

        # 🚀 YOUTUBE UPLOADER
        self.uploader = YouTubeRealUploader()

        # 🧠 SELF LEARNING SYSTEM
        self.learning = SelfLearning()

        # 📊 FEEDBACK SYSTEM
        self.feedback = YouTubeFeedback()

        # 📈 REAL ANALYTICS SYSTEM
        self.analytics = YouTubeAnalytics()

    # =========================
    # FULL AUTOPILOT PIPELINE
    # =========================
    def run(self, user_input: str, channel_key="motivational"):

        if not user_input:
            return {"error": "no_input_provided"}

        # 🧠 1. BRAIN
        brain_output = self.brain.process(user_input)

        # 💰 2. MONEY ENGINE
        money_output = self.money.process(user_input)

        # 📺 3. VIRAL ENGINE
        viral_output = self.viral.analyze([
            {"title": user_input}
        ])

        # 📊 4. MONEY OPTIMIZER
        optimized_output = self.optimizer.analyze(viral_output)

        # 📲 5. CONTENT ENGINE
        content_output = self.content.generate(viral_output)

        short = content_output["shorts"][0]

        # 🎥 6. VIDEO RENDER
        video_output = self.renderer.render(short)

        # 🎙️ 7. VOICE GENERATION
        voice_output = self.voice.generate_voice(short)

        # 📝 8. SUBTITLES
        subtitle_output = self.subtitles.generate(short)

        # 📺 9. CHANNEL SELECTION
        selected_channel = self.channels.select_channel(channel_key)

        # 🚀 10. UPLOAD VIDEO
        upload_output = self.uploader.upload_video(
            file_path="video.mp4",
            title=short["title"],
            description=short["hook"]
        )

        # 📊 11. REAL ANALYTICS (YouTube API)
        analytics_output = self.analytics.analyze_video(
            upload_output.get("video_id", "unknown")
        )

        # 🧠 12. SELF LEARNING FEEDBACK LOOP
        try:
            topic = viral_output[0].get("topic", "general")
            viral_score = viral_output[0].get("virality_score", 0.5)

            money_score = optimized_output.get("results", [{}])[0].get("score", 0.5)

            self.learning.store(topic, viral_score, money_score)

        except:
            pass

        # 📊 13. FEEDBACK TRACKING
        try:
            self.feedback.store(
                video_id=upload_output.get("video_id", "unknown"),
                views=analytics_output.get("stats", {}).get("views", 0),
                likes=analytics_output.get("stats", {}).get("likes", 0),
                topic=viral_output[0].get("topic", "general")
            )
        except:
            pass

        # =========================
        # FINAL OUTPUT
        # =========================
        return {
            "status": "FULL AUTOPILOT v12 (COMPLETE AI YOUTUBE SYSTEM)",

            "input": user_input,

            "selected_channel": selected_channel,

            "brain": brain_output,
            "money": money_output,

            "viral": viral_output,
            "money_optimized": optimized_output,

            "content": content_output,

            "video": video_output,
            "voice": voice_output,
            "subtitles": subtitle_output,

            "upload": upload_output,
            "analytics": analytics_output,

            "learning": "active",
            "feedback": "active"
        }