from app.youtube_system.upload.real_uploader import YouTubeRealUploader

uploader = YouTubeRealUploader()

result = uploader.upload_video(
    file_path="video.mp4",
    title="🔥 AI Autopilot First Upload Test",
    description="This is a test upload from my AI system"
)

print(result)