# assemble.py
import os, random
from moviepy.editor import VideoFileClip, AudioFileClip, CompositeVideoClip, TextClip, ColorClip

W, H = 1080, 1920

def pick_bg():
    bgdir = "./assets/bg"
    if not os.path.exists(bgdir):
        os.makedirs(bgdir, exist_ok=True)
    files = [f"{bgdir}/{x}" for x in os.listdir(bgdir) if x.lower().endswith((".mp4", ".mov"))]
    return random.choice(files) if files else None

def assemble(video_out, voice_path, lines, font_path):
    voice = AudioFileClip(voice_path)
    duration = voice.duration
    bg_path = pick_bg()

    if bg_path:
        bg = VideoFileClip(bg_path).subclip(0, min(duration, VideoFileClip(bg_path).duration)).resize(height=H)
    else:
        bg = ColorClip(size=(W, H), color=(15, 15, 15)).set_duration(duration)

    bg = bg.set_audio(voice)
    clips = [bg]

    y_pos = int(H * 0.75)
    for ln in lines:
        txt = (TextClip(ln["text"],
                        fontsize=64,
                        font=font_path,
                        color="white",
                        stroke_color="black",
                        stroke_width=3,
                        method="caption",
                        size=(int(W*0.9), None))
               .set_position(("center", y_pos))
               .set_duration(ln["d"])
               .set_start(ln["t"]))
        clips.append(txt)

    final = CompositeVideoClip(clips, size=(W, H))
    final.write_videofile(video_out, fps=30, codec="libx264", audio_codec="aac", threads=4)
    return video_out
