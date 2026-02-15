# YouTube Audio Downloader

A simple Python script to download audio from YouTube videos and save them as MP3 files.

## Description

This tool uses `yt-dlp` to extract and download audio from YouTube videos. It automatically converts the audio to MP3 format with maximum quality (320 kbps).

## Prerequisites

Before running this program, you need to install:

1. **Python 3.6 or higher**
   - Download from [python.org](https://www.python.org/downloads/)

2. **yt-dlp library**
```bash
   pip install yt-dlp
```

3. **FFmpeg** (required for audio conversion)
   - **Windows**: Download from [ffmpeg.org](https://ffmpeg.org/download.html) and add to PATH
   - **Mac**: `brew install ffmpeg`
   - **Linux**: `sudo apt install ffmpeg`

## How to Run

1. Clone or download this repository

2. Install dependencies:
```bash
   pip install yt-dlp
```

3. Run the script:
```bash
   python youtube_downloader.py
```

4. The script will download the audio to the `downloads` folder witihn the project directory

## Usage

Edit the `url` variable in the script with your YouTube video URL:
```python
url = "https://www.youtube.com/watch?v=YOUR_VIDEO_ID"
download_audio(url)
```

You can also specify a custom output path and format:
```python
download_audio(url, output_path="my_music", format="mp3")
```

## Supported Formats

- mp3 (default)
- m4a
- wav
- flac
- opus
