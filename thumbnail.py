# thumbnail.py
from PIL import Image, ImageDraw, ImageFont, ImageFilter

def make_thumbnail(text, out_path="thumbnail.jpg", font_path="./assets/fonts/NotoSansCJK-Bold.otf"):
    W,H = 1080,1920
    img = Image.new("RGB",(W,H),(25,25,45))
    glow = Image.new("RGB",(W,H),(255,100,100))
    glow = glow.filter(ImageFilter.GaussianBlur(150))
    img = Image.blend(img, glow, 0.2)
    draw = ImageDraw.Draw(img)
    font = ImageFont.truetype(font_path, 120)
    draw.multiline_text((W//2, H//2), text, font=font, fill="white", anchor="mm", align="center")
    img.save(out_path, quality=92)
    return out_path
