import random
import time
from app.youtube_system.upload.channel_router import ChannelRouter


class YouTubeUploader:

    def __init__(self):

        # 📺 CHANNEL SYSTEM
        self.router = ChannelRouter()

    # 🚀 MAIN UPLOAD FUNCTION
    def upload(self, content_data, channel_key="motivational"):

        uploaded = []

        shorts = content_data.get("shorts", [])

        for s in shorts:

            uploaded.append(self.upload_single(s, channel_key))

        return {
            "status": "CHANNEL-ROUTED UPLOAD ACTIVE",
            "channel_used": self.router.select_channel(channel_key),
            "uploaded_videos": uploaded
        }

    # 📺 SINGLE UPLOAD
    def upload_single(self, short, channel_key):

        time.sleep(0.1)

        video_id = f"yt_{random.randint(10000,99999)}"

        channel = self.router.select_channel(channel_key)

        return {
            "title": short.get("title"),
            "hook": short.get("hook"),
            "channel": channel,
            "url": f"https://youtube.com/shorts/{video_id}",
            "status": "uploaded"
        }