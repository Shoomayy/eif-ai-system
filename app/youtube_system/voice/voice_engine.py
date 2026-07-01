from gtts import gTTS


class VoiceEngine:

    def __init__(self):

        self.output_file = "voice.mp3"

    # 🎙️ CREATE VOICE FROM SCRIPT
    def generate_voice(self, script_data):

        text = self.build_text(script_data)

        tts = gTTS(text=text, lang="en")

        tts.save(self.output_file)

        return {
            "status": "voice_created",
            "file": self.output_file
        }

    # 🧠 CONVERT SCRIPT TO SPEECH TEXT
    def build_text(self, script_data):

        hook = script_data.get("hook", "")
        script = script_data.get("script", [])

        full_text = hook + ". "

        for line in script:
            full_text += line + ". "

        return full_text