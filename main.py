import yt_dlp


def download_audio(url, output_path="downloads", format="mp3"):
    ydl_opts = {
        'format': 'bestaudio/best',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': format,
            'preferredquality': '320',
        }],
        'outtmpl': f'{output_path}/%(title)s.%(ext)s',
        'quiet': False,
        'no_warnings': False,
    }
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            print(f"Downloaded: {info['title']}")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    download_audio("https://www.youtube.com/watch?v=dQw4w9WgXcQ", format="mp3")