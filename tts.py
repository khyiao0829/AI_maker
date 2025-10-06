# tts.py
import os, requests, json
from dotenv import load_dotenv
from pydub import AudioSegment

load_dotenv()

def synthesize_tts(text, out_path="voice.mp3"):
    url = "https://api.elevenlabs.io/v1/text-to-speech/21m00Tcm4TlvDq8ikWAM"  # 예시: 일본어 보이스 ID
    headers = {
        "xi-api-key": os.getenv("ELEVEN_API_KEY"),
        "Content-Type": "application/json"
    }
    payload = {
        "text": text,
        "model_id": "eleven_multilingual_v2"
    }
    r = requests.post(url, headers=headers, data=json.dumps(payload))
    r.raise_for_status()
    with open(out_path, "wb") as f:
        f.write(r.content)
    seg = AudioSegment.from_file(out_path)
    seg.export(out_path, format="mp3")
    return out_path
