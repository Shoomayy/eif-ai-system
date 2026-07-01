import random
import time


class YouTubeUploader:

    # 🚀 MAIN UPLOAD FUNCTION
    def upload(self, shorts_data):

        uploaded = []

        for short in shorts_data.get("shorts", []):

            uploaded.append(self.upload_single(short))

        return {
            "status": "UPLOAD SYSTEM ACTIVE (SIMULATED MODE)",
            "uploaded_videos": uploaded,
            "total_uploaded": len(uploaded)
        }

    # 📺 SINGLE UPLOAD
    def upload_single(self, short):

        # simulate upload delay
        time.sleep(0.2)

        video_id = f"yt_{random.randint(10000,99999)}"

        return {
            "title": short.get("title"),
            "hook": short.get("hook"),
            "url": f"https://youtube.com/shorts/{video_id}",
            "status": "uploaded"
        }