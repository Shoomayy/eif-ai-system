import os
from googleapiclient.discovery import build


class YouTubeAnalytics:

    def __init__(self):

        self.api_key = os.getenv("YOUTUBE_API_KEY", "123apihere123")

        self.youtube = build(
            "youtube",
            "v3",
            developerKey=self.api_key
        )

    # 📊 GET REAL VIDEO STATS
    def get_video_stats(self, video_id):

        request = self.youtube.videos().list(
            part="statistics,snippet",
            id=video_id
        )

        response = request.execute()

        if not response["items"]:
            return None

        item = response["items"][0]

        stats = item["statistics"]

        return {
            "views": int(stats.get("viewCount", 0)),
            "likes": int(stats.get("likeCount", 0)),
            "comments": int(stats.get("commentCount", 0))
        }

    # 🧠 CALCULATE PERFORMANCE SCORE
    def score(self, stats):

        if not stats:
            return 0

        views = stats["views"]
        likes = stats["likes"]

        if views == 0:
            return 0

        engagement = (likes / views) * 100

        return round(engagement, 2)

    # 📈 ANALYZE VIDEO PERFORMANCE
    def analyze_video(self, video_id):

        stats = self.get_video_stats(video_id)

        return {
            "video_id": video_id,
            "stats": stats,
            "performance_score": self.score(stats)
        }