from moviepy.editor import (
    TextClip,
    CompositeVideoClip,
    ColorClip,
    AudioFileClip
)


class FFmpegEngine:

    def __init__(self):

        self.output_file = "video.mp4"

    # 🎬 REAL VIDEO RENDER (MP4)
    def render(self, video_data, voice_data=None):

        title = video_data.get("title", "AI Video")
        hook = video_data.get("hook", "")
        script = video_data.get("script", [])

        # 🖤 BACKGROUND (SHORTS FORMAT)
        background = ColorClip(size=(1080, 1920), color=(0, 0, 0), duration=10)

        # 🧠 TEXT CLIPS
        clips = []

        clips.append(
            TextClip(title, fontsize=70, color='white')
            .set_position("center")
            .set_duration(10)
        )

        clips.append(
            TextClip(hook, fontsize=50, color='yellow')
            .set_position(("center", 500))
            .set_duration(10)
        )

        # 🎙️ OPTIONAL VOICE
        audio = None
        if voice_data and "file" in voice_data:
            try:
                audio = AudioFileClip(voice_data["file"])
            except:
                audio = None

        # 🎬 COMBINE ALL
        final = CompositeVideoClip([background, *clips])

        if audio:
            final = final.set_audio(audio)

        # 💾 EXPORT REAL MP4
        final.write_videofile(
            self.output_file,
            fps=24,
            codec="libx264",
            audio_codec="aac"
        )

        return {
            "status": "REAL MP4 VIDEO GENERATED",
            "file": self.output_file
        }