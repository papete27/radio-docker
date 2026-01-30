import os
import subprocess
import shlex
import time

SOURCE_DIR = "source"
PLAYLIST_FILE = "playlist.txt"

ICECAST_HOST = "icecast"
ICECAST_PORT = 8000
ICECAST_MOUNT = "radio"
ICECAST_SOURCE_PASSWORD = os.getenv("ICECAST_SOURCE_PASSWORD")

def build_playlist():
    files = [
        f for f in os.listdir(SOURCE_DIR)
        if f.lower().endswith(".mp3")
    ]

    if not files:
        raise RuntimeError("No hay archivos MP3 en el directorio 'source'.")

    files.sort()

    with open(PLAYLIST_FILE, "w", encoding="utf-8") as f:
        for mp3 in files:
            fullpath = os.path.abspath(os.path.join(SOURCE_DIR, mp3))
            fullpath = fullpath.replace("\\", "/")
            escaped = shlex.quote(fullpath)
            f.write(f"file {escaped}\n")

    print(f"Playlist generada con {len(files)} temas.")

def start_ffmpeg():
    url = f"icecast://source:{ICECAST_SOURCE_PASSWORD}@{ICECAST_HOST}:{ICECAST_PORT}/{ICECAST_MOUNT}"

    cmd = [
        "ffmpeg",
        "-re",
        "-stream_loop", "-1",
        "-f", "concat",
        "-safe", "0",
        "-i", PLAYLIST_FILE,
        "-c:a", "libmp3lame",
        "-b:a", "128k",
        "-content_type", "audio/mpeg",
        "-f", "mp3",
        url
    ]

    print("Enviando stream a Icecast…")
    print("URL del stream:", f"http://localhost:8001/{ICECAST_MOUNT}")

    subprocess.run(cmd)

def main():
    os.makedirs(SOURCE_DIR, exist_ok=True)

    while True:
        try:
            print("Generando playlist…")
            build_playlist()
            print("Iniciando ffmpeg…")
            start_ffmpeg()
        except Exception as e:
            print("Error en streamer:", e)
        print("Reintentando en 5 segundos…")
        time.sleep(5)

if __name__ == "__main__":
    main()
