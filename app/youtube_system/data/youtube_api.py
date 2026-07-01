from googleapiclient.discovery import build


class YouTubeAPI:

    def __init__(self, api_key):

        self.youtube = build("youtube", "v3", developerKey=api_key)

    def get_trending(self):

        request = self.youtube.videos().list(
            part="snippet,statistics",
            chart="mostPopular",
            regionCode="US",
            maxResults=5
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