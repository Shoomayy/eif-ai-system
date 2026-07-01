from moviepy.editor import TextClip, CompositeVideoClip, ColorClip


class VideoRenderEngine:

    def __init__(self):

        self.output_file = "video.mp4"

    # 🎬 REAL VIDEO RENDER
    def render(self, script_data):

        title = script_data.get("title", "AI Video")
        hook = script_data.get("hook", "")
        script = script_data.get("script", [])

        # 🖤 BACKGROUND
        background = ColorClip(size=(1080, 1920), color=(0, 0, 0), duration=10)

        # 🧠 TEXT ELEMENTS
        text_clips = []

        text_clips.append(
            TextClip(title, fontsize=70, color='white')
            .set_position("center")
            .set_duration(10)
        )

        text_clips.append(
            TextClip(hook, fontsize=50, color='yellow')
            .set_position(("center", 400))
            .set_duration(10)
        )

        # 🎬 FINAL COMPOSITE
        final = CompositeVideoClip([background, *text_clips])

        # 💾 EXPORT MP4
        final.write_videofile(self.output_file, fps=24)

        return {
            "status": "REAL VIDEO RENDERED",
            "file": self.output_file
        }