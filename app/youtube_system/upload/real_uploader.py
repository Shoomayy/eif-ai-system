import os
import google_auth_oauthlib.flow
import googleapiclient.discovery
import googleapiclient.http


class YouTubeRealUploader:

    def __init__(self):

        # 🔑 API KEY PLACEHOLDER (NOT USED FOR UPLOAD, ONLY FOR STRUCTURE)
        self.api_key = "123apihere123"

        # 📺 YOUTUBE UPLOAD SCOPE
        self.scopes = ["https://www.googleapis.com/auth/youtube.upload"]

        self.youtube = None

    # 🔐 AUTHENTICATION FLOW (FIXED VERSION)
    def authenticate(self):

        # ⚠️ MUST EXIST IN BACKEND ROOT
        # client_secret.json

        flow = google_auth_oauthlib.flow.InstalledAppFlow.from_client_secrets_file(
            "client_secret.json",
            self.scopes
        )

        # ✅ FIXED: correct modern method
        credentials = flow.run_local_server(port=0)

        self.youtube = googleapiclient.discovery.build(
            "youtube",
            "v3",
            credentials=credentials
        )

    # 🚀 REAL UPLOAD FUNCTION
    def upload_video(self, file_path, title, description=""):

        if self.youtube is None:
            raise Exception("Not authenticated. Run authenticate() first.")

        if not os.path.exists(file_path):
            raise Exception(f"Video file not found: {file_path}")

        request_body = {
            "snippet": {
                "title": title,
                "description": description,
                "categoryId": "22"
            },
            "status": {
                "privacyStatus": "public"
            }
        }

        media = googleapiclient.http.MediaFileUpload(file_path)

        request = self.youtube.videos().insert(
            part="snippet,status",
            body=request_body,
            media_body=media
        )

        response = request.execute()

        return {
            "status": "uploaded",
            "video_id": response["id"],
            "url": f"https://youtube.com/watch?v={response['id']}"
        }