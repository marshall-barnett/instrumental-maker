import yt_dlp
from yt_dlp import YoutubeDL

def extract_audio(url):
    ydl_opts = {
        'format': 'm4a/bestaudio/best',
        'postprocessors': [{  # Extract audio using ffmpeg
        'key': 'FFmpegExtractAudio',
        'preferredcodec': 'mp3',
    }]
}

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
     error_code = ydl.download([url])


extract_audio("https://www.youtube.com/watch?v=fk1bxHi6iSI")




