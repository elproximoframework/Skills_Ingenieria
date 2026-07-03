import os
import sys
import re

# BASE_DIR se reemplaza al copiar el script al directorio del usuario
BASE_DIR = r"BASE_DIR_PLACEHOLDER"

try:
    from static_ffmpeg import add_paths
    add_paths()
    HAS_FFMPEG = True
except ImportError:
    HAS_FFMPEG = False

try:
    import yt_dlp
except ImportError:
    print("Error: No se encontró la librería yt-dlp.")
    print("Ejecuta: pip install yt-dlp")
    sys.exit(1)


def progress_hook(d):
    """Muestra el progreso de la descarga en tiempo real."""
    if d["status"] == "downloading":
        p = d.get("_percent_str", "0%")
        s = d.get("_speed_str", "N/A")
        t = d.get("_eta_str", "N/A")
        filename = os.path.basename(d.get("filename", "video"))
        sys.stdout.write(f"\r  -> Descargando: {p} a {s} (ETA: {t}) | {filename[:40]}...")
        sys.stdout.flush()
    elif d["status"] == "finished":
        print(f"\n  -> Descarga completada.")


def descargar_video(url, output_path):
    """Descarga un vídeo con alta calidad."""
    ydl_opts = {
        "format": "bestvideo+bestaudio/best",
        "outtmpl": output_path,
        "writethumbnail": False,
        "concurrent_fragment_downloads": 5,
        "progress_hooks": [progress_hook],
        "quiet": True,
        "no_warnings": True,
    }

    print(f"  Analizando: {url}")
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            title = info.get("title", "Video")
            ext = info.get("ext", "mp4")
            print(f"  [OK] '{title}' descargado.")
    except Exception as e:
        print(f"\n  [ERROR] No se pudo descargar {url}: {str(e)}")


def main():
    enlaces_file = os.path.join(BASE_DIR, "enlaces.txt")

    if not os.path.exists(enlaces_file):
        print(f"Error: No se encontró {enlaces_file}")
        return

    if not HAS_FFMPEG:
        print("--- ADVERTENCIA ---")
        print("No se detectó 'static-ffmpeg'. La calidad podría estar limitada a 720p.")
        print("Para máxima calidad: pip install static-ffmpeg")
        print("-------------------\n")

    urls = []
    with open(enlaces_file, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            match = re.search(r"\((https?://[^\)]+)\)", line)
            if match:
                url = match.group(1)
            elif "http" in line:
                url = line
            else:
                continue
            if "youtube.com" in url or "youtu.be" in url:
                urls.append(url)

    if not urls:
        print("No se encontraron enlaces de YouTube en enlaces.txt")
        return

    print(f"--- DESCARGANDO {len(urls)} VÍDEOS ---")

    for i, url in enumerate(urls, 1):
        print(f"\n[{i}/{len(urls)}] Video{i}")
        # Usar Video1.mp4, Video2.mp4, etc. como nombre de salida
        output_path = os.path.join(BASE_DIR, f"Video{i}.%(ext)s")
        descargar_video(url, output_path)

    print("\n¡Proceso finalizado! Vídeos guardados como Video1, Video2, etc.")


if __name__ == "__main__":
    main()
