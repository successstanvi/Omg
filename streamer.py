import subprocess
import time
from config import YOUTUBE_RTMP, WIDTH, HEIGHT, FPS

black_process = None

def start_black_stream():
    global black_process
    if black_process:
        black_process.kill()

    cmd = [
        "ffmpeg","-loglevel","quiet","-re","-f","lavfi",
        "-i",f"color=c=black:s={WIDTH}x{HEIGHT}:r={FPS}",
        "-c:v","libx264","-preset","ultrafast","-tune","zerolatency",
        "-pix_fmt","yuv420p","-f","flv",YOUTUBE_RTMP
    ]
    black_process = subprocess.Popen(cmd)

def stream_video(video_path):
    global black_process
    if black_process:
        black_process.kill()

    cmd = [
        "ffmpeg","-loglevel","quiet","-re","-i",video_path,
        "-c:v","libx264","-preset","ultrafast","-tune","zerolatency",
        "-pix_fmt","yuv420p","-f","flv",YOUTUBE_RTMP
    ]
    subprocess.run(cmd)
    time.sleep(0.3)
    start_black_stream()
