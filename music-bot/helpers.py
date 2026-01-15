import yt_dlp

ydlp_params = {
    "format": "bestaudio/bestaudio",
    "noplaylist": True,
    "youtube_include_dash_manifest": False,
    "youtube_include_hls_manifest": False,
}

def get_vid(query):
    query = 'ytsearch1: ' + query
    with yt_dlp.YoutubeDL(ydlp_params) as ydlp:
        return ydlp.extract_info(query, download=False)


