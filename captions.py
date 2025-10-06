# captions.py
import pysrt

def seconds_to_srt_time(s):
    h, s = divmod(s, 3600)
    m, s = divmod(s, 60)
    sec = int(s)
    ms = int((s - sec) * 1000)
    return pysrt.SubRipTime(hours=int(h), minutes=int(m), seconds=sec, milliseconds=ms)

def build_srt(lines, out_path="captions.srt"):
    subs = pysrt.SubRipFile()
    t = 0.0
    for i, ln in enumerate(lines, start=1):
        start = seconds_to_srt_time(t)
        end = seconds_to_srt_time(t + ln["d"])
        subs.append(pysrt.SubRipItem(index=i, start=start, end=end, text=ln["text"]))
        t += ln["d"]
    subs.save(out_path, encoding="utf-8")
    return out_path
