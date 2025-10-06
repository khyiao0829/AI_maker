# uploader.py
import os, pickle
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]

def get_youtube():
    creds = None
    if os.path.exists("token.pickle"):
        with open("token.pickle","rb") as f: creds = pickle.load(f)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(os.getenv("YOUTUBE_CLIENT_SECRETS"), SCOPES)
            creds = flow.run_local_server(port=0)
        with open("token.pickle","wb") as f: pickle.dump(creds,f)
    return build("youtube","v3",credentials=creds)

def upload(video_path, title, desc, tags, category_id="27", thumb_path=None):
    yt = get_youtube()
    body = {
        "snippet": {"title": title, "description": desc, "tags": tags, "categoryId": category_id},
        "status": {"privacyStatus": "public"}
    }
    media = MediaFileUpload(video_path, chunksize=-1, resumable=True)
    resp = yt.videos().insert(part="snippet,status", body=body, media_body=media).execute()
    vid = resp["id"]
    if thumb_path:
        yt.thumbnails().set(videoId=vid, media_body=thumb_path).execute()
    return vid
