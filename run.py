# run.py
import os, json, datetime
from dotenv import load_dotenv
from script_gen import generate_script
from tts import synthesize_tts
from captions import build_srt
from assemble import assemble
from thumbnail import make_thumbnail
from uploader import upload

import os
print("DEBUG: OPENAI_API_KEY =", os.getenv("OPENAI_API_KEY")[:10])

def main(topic):
    load_dotenv()
    date = datetime.date.today().isoformat()
    outdir = f"./out/{date}"
    os.makedirs(outdir, exist_ok=True)

    data = generate_script(topic)
    with open(f"{outdir}/script.json","w",encoding="utf-8") as f:
        json.dump(data,f,ensure_ascii=False,indent=2)

    full_text = " ".join([ln["text"] for ln in data["lines"]])
    voice_path = f"{outdir}/voice.mp3"
    synthesize_tts(full_text, out_path=voice_path)

    srt_path = f"{outdir}/captions.srt"
    build_srt(data["lines"], out_path=srt_path)

    video_path = f"{outdir}/video.mp4"
    assemble(video_path, voice_path, data["lines"], os.getenv("FONT_PATH"))

    thumb_path = f"{outdir}/thumbnail.jpg"
    make_thumbnail(data["title"], out_path=thumb_path, font_path=os.getenv("FONT_PATH"))

    desc = data["cta"] + "\n" + os.getenv("DEFAULT_HASHTAGS")
    tags = [t.strip("#") for t in os.getenv("DEFAULT_HASHTAGS","#Shorts").split()]
    vid = upload(video_path, data["title"], desc, tags, os.getenv("CHANNEL_DEFAULT_CATEGORY_ID"), thumb_path)
    print("Uploaded:", vid)

if __name__ == "__main__":
    main("そうなんだ")
