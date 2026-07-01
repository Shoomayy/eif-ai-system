class ChannelRouter:

    def __init__(self):

        # 📺 YOUR CHANNELS
        self.channels = {
            "motivational": "Motivational World",
            "personal": "Personal Channel",
            "business": "Business Channel"
        }

    # 🎯 MANUAL SELECT
    def select_channel(self, key):

        return self.channels.get(key, "Personal Channel")

    # 📋 VIEW ALL CHANNELS
    def list_channels(self):

        return self.channels