from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
import yt_dlp

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"],
                   allow_methods=["*"], allow_headers=["*"])


@app.get("/")
def home():
    return {"status": "ok"}


@app.get("/info")
def info(url: str = Query(...)):
    opts = {"quiet": True, "no_warnings": True,
            "skip_download": True,
            "extractor_args": {"youtube": {
                "player_client": ["ios", "android", "web"]}}}
    try:
        with yt_dlp.YoutubeDL(opts) as ydl:
            data = ydl.extract_info(url, download=False)
    except Exception as e:
        return {"error": str(e)[:200]}
    formats = []
    for f in data.get("formats", []):
        if f.get("url"):
            formats.append({
                "id": f.get("format_id"),
                "label": f.get("format_note")
                    or f.get("resolution") or "file",
                "ext": f.get("ext"),
                "url": f.get("url")})
    return {"title": data.get("title"),
            "thumbnail": data.get("thumbnail"),
            "formats": formats[-12:]}
