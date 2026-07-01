class SubtitleEngine:

    def __init__(self):

        self.output_file = "subtitles.srt"

    # 🧠 GENERATE SUBTITLES FROM SCRIPT
    def generate(self, script_data):

        script = script_data.get("script", [])

        subtitles = []

        time_start = 0

        for i, line in enumerate(script):

            start = time_start
            end = time_start + 3

            subtitles.append(self.format_srt(i+1, start, end, line))

            time_start += 3

        srt_content = "\n".join(subtitles)

        with open(self.output_file, "w") as f:
            f.write(srt_content)

        return {
            "status": "SUBTITLES GENERATED",
            "file": self.output_file
        }

    # 🎬 FORMAT SRT
    def format_srt(self, index, start, end, text):

        return f"""{index}
00:00:{start:02},000 --> 00:00:{end:02},000
{text}
"""