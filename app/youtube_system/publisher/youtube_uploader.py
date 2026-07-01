import random
import time


class YouTubeUploader:

    # 🚀 MAIN UPLOAD FUNCTION
    def upload(self, shorts_data):

        uploaded = []

        for short in shorts_data["shorts"]:

            result = self.upload_single(short)
            uploaded.append(result)

        return {
            "status": "UPLOAD SYSTEM ACTIVE (SIMULATED MODE)",
            "uploaded": uploaded,
            "total_uploaded": len(uploaded)
        }

    # 📺 SINGLE UPLOAD SIMULATION
    def upload_single(self, short):

        time.sleep(0.2)

        video_id = f"yt_{random.randint(10000,99999)}"

        return {
            "title": short["title"],
            "hook": short["hook"],
            "url": f"https://youtube.com/shorts/{video_id}",
            "status": "uploaded"
        }