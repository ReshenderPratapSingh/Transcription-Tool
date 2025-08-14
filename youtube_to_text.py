import os
import whisper
import yt_dlp

def download_audio(youtube_url, output_path="downloaded_audio.mp3"):
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': 'downloaded_audio.%(ext)s',  # Save actual format first
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        print("Downloading audio...")
        ydl.download([youtube_url])

def transcribe_audio(audio_path):
    print("Loading Whisper model...")
    model = whisper.load_model("base")
    print("Transcribing...")
    result = model.transcribe(audio_path)
    return result["text"]

if __name__ == "__main__":
    youtube_link = input("Enter YouTube video link: ")  # <-- This is where you’ll enter the link
    audio_file = "downloaded_audio.mp3"

    download_audio(youtube_link, audio_file)
    transcript = transcribe_audio(audio_file)

    with open("transcript.txt", "w", encoding="utf-8") as f:
        f.write(transcript)

    print("\n✅ Transcript saved to transcript.txt")
