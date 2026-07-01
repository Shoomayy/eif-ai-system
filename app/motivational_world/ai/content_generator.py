class ContentGenerator:

    def generate(self, trend: str):

        return {
            "trend": trend,

            "tiktok": f"You are failing because of {trend}. Here's why...",
            "instagram": f"{trend.upper()} is what separates winners from losers.",
            "youtube": f"The truth about {trend} nobody tells you..."
        }