from app.youtube_system.upload.real_uploader import YouTubeRealUploader

uploader = YouTubeRealUploader()

uploader.authenticate()

print("AUTH SUCCESS — READY FOR UPLOAD")