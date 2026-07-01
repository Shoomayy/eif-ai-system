class YouTubeFeedback:

    def __init__(self):

        # 🧠 memory store (simple local version)
        self.data = {}

    # 📊 STORE REAL PERFORMANCE DATA
    def store(self, video_id, views, likes, topic):

        if topic not in self.data:
            self.data[topic] = []

        self.data[topic].append({
            "video_id": video_id,
            "views": views,
            "likes": likes,
            "score": self.calculate_score(views, likes)
        })

    # 🧠 CALCULATE VIRAL SCORE FROM REAL DATA
    def calculate_score(self, views, likes):

        if views == 0:
            return 0

        engagement = (likes / views) * 100

        return round(engagement, 2)

    # 📈 GET BEST PERFORMING TOPICS
    def best_topics(self):

        results = []

        for topic, videos in self.data.items():

            avg_score = sum(v["score"] for v in videos) / len(videos)

            results.append({
                "topic": topic,
                "avg_score": round(avg_score, 2),
                "videos": len(videos)
            })

        return sorted(results, key=lambda x: x["avg_score"], reverse=True)