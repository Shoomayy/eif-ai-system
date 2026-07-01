from googleapiclient.discovery import build
import os


class YouTubeRealTrends:

    def __init__(self, api_key=None):

        # 🔑 SAFE KEY LOADING
        self.api_key = api_key or os.getenv("YOUTUBE_API_KEY", "AIzaSyCPDleunSWro9hPMhZ2lSTJ_nJhgYKeCGc")

        # 🧠 IF NO REAL KEY → RUN IN MOCK MODE
        self.mock_mode = self.api_key == "AIzaSyCPDleunSWro9hPMhZ2lSTJ_nJhgYKeCGc"

        if not self.mock_mode:
            self.youtube = build(
                "youtube",
                "v3",
                developerKey=self.api_key
            )
        else:
            self.youtube = None

    # 📺 TREND FUNCTION (SAFE)
    def get_trending(self, region="US", max_results=10):

        # 🟡 MOCK MODE (SAFE)
        if self.mock_mode:
            return [
                {"title": "discipline changed my life", "views": 1200, "likes": 200},
                {"title": "money mindset secrets", "views": 2400, "likes": 400},
                {"title": "focus is everything", "views": 1800, "likes": 300}
            ]

        # 🟢 LIVE MODE (REAL YOUTUBE)
        request = self.youtube.videos().list(
            part="snippet,statistics",
            chart="mostPopular",
            regionCode=region,
            maxResults=max_results
        )

        response = request.execute()

        videos = []

        for item in response["items"]:
            videos.append({
                "title": item["snippet"]["title"],
                "views": int(item["statistics"].get("viewCount", 0)),
                "likes": int(item["statistics"].get("likeCount", 0))
            })

        return videos