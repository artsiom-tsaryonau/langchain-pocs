from pathlib import Path
from langchain_core.tools import tool
from langchain_ollama import ChatOllama

import yt_dlp

download_path = Path("./yt_download")
download_path.mkdir(exist_ok=True)

YT_DLP_BASED_PARAMS = {
    "no_warnings": True,
    "quiet": True,
    "audioquality": "0",
    "outtmpl": str(download_path / "%(title)s" / "%(title)s.%(ext)s"),
    "noplaylist": True,
    "extract_flat": False,
    "writethumbnail": True,
    "cookiefile": "cookies.txt"
}

def _search_video(query: str) -> dict | None:
    info_params = {
        **YT_DLP_BASED_PARAMS,
        "extract_flat": False,
    }
    try:
        yt_query = f"ytsearch1:{query}"
        with yt_dlp.YoutubeDL(info_params) as ydl:
            info = ydl.extract_info(yt_query, download=False)
            if not info or "entries" not in info or len(info["entries"]) == 0:
                return None
            return info["entries"][0]
    except Exception:
        return None
    
def download_and_store_track(video_info: dict, query: str) -> str:
    downloaded_files = []

    def progress_hook(d):
        if d["status"] == "finished":
            downloaded_files.append(d["filename"])

    ydl_opts = {
        **YT_DLP_BASED_PARAMS,
        "format": "bestaudio/best",
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }
        ],
        "progress_hooks": [progress_hook],
    }

    try:
        yt_query = f"ytsearch1:{query}"
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([yt_query])
            
            if downloaded_files:
                music_file = downloaded_files[0]
                # Ensure .mp3 extension
                music_file_path = Path(music_file)
                if music_file_path.suffix.lower() != ".mp3":
                    music_file = str(music_file_path.with_suffix(".mp3"))

                title = video_info.get("title", "Unknown Title")
                artist = video_info.get("uploader", "Unknown Artist")

                return (
                    f"Downloaded and playing: '{title}' by {artist}\n"
                    f"File saved as: {Path(music_file).name}\n"
                )
            else:
                return f"Download completed for: {query}, but no files were found."
                
    except Exception as e:
        raise Exception(f"Failed to download track: {str(e)}")

@tool
def download(query: str) -> str:
    """
        args:
            query: string with a song to download
        returns: downloaded track metadata
    """
    try:
        video_info = _search_video(query)
        if not video_info:
            return "Video has not been found"
        return download_and_store_track(video_info, query)
    except Exception as e:
        error_msg = f"Error processing request: {str(e)}"
        return error_msg
    
llm = ChatOllama(
    model="gpt-oss:20b",
    validate_model_on_init=True,
    temperature=0
).bind_tools([download])

result = llm.invoke("Download the video Pathfinder - When The Sunrise Breaks The Darkness")
tool_call = result.tool_calls[0] # one function here

match tool_call['name']:
    case "download": 
        result = download.invoke(tool_call)

print(result.content) # true
