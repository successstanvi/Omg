from moviepy.video.io.ImageSequenceClip import ImageSequenceClip

from PIL import Image, ImageDraw, ImageFont
import numpy as np, uuid
from config import WIDTH, HEIGHT, FPS, FONT_PATH

def generate_animation(name):
    frames = []
    font = ImageFont.truetype(FONT_PATH, 120)

    for i in range(1, len(name)+1):
        img = Image.new("RGB",(WIDTH,HEIGHT),"black")
        d = ImageDraw.Draw(img)
        d.text((WIDTH//2,HEIGHT//2),name[:i],fill="white",font=font,anchor="mm")
        frames.append(np.array(img))

    for _ in range(20):
        frames.append(frames[-1])

    for i in range(len(name),0,-1):
        img = Image.new("RGB",(WIDTH,HEIGHT),"black")
        d = ImageDraw.Draw(img)
        d.text((WIDTH//2,HEIGHT//2),name[:i],fill="white",font=font,anchor="mm")
        frames.append(np.array(img))

    clip = ImageSequenceClip(frames,fps=FPS)
    out = f"/tmp/{uuid.uuid4().hex}.mp4"
    clip.write_videofile(out,codec="libx264",audio=False,logger=None)
    return out
