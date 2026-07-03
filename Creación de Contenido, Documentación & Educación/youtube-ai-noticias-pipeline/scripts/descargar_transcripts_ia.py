import os
import sys

# BASE_DIR se reemplaza al copiar el script al directorio del usuario
BASE_DIR = r"BASE_DIR_PLACEHOLDER"

try:
    from static_ffmpeg import add_paths
    add_paths()
except ImportError:
    print("Advertencia: static-ffmpeg no está instalado.")

try:
    import yt_dlp
    import whisper
except ImportError:
    print("Error: No se encontraron las librerías necesarias.")
    print("Ejecuta: pip install yt-dlp openai-whisper static-ffmpeg")
    sys.exit(1)


def format_timestamp(seconds: float):
    """Convierte segundos a formato [MM:SS] o [HH:MM:SS]."""
    td_hours, remainder = divmod(int(seconds), 3600)
    td_mins, td_secs = divmod(remainder, 60)
    if td_hours > 0:
        return f"[{td_hours:02d}:{td_mins:02d}:{td_secs:02d}]"
    return f"[{td_mins:02d}:{td_secs:02d}]"


def transcribe_with_whisper(audio_path):
    """Carga el modelo de IA y transcribe el audio con marcas de tiempo."""
    print(f"  -> Cargando modelo Whisper (base)...")
    model = whisper.load_model("base")
    print(f"  -> Transcribiendo audio...")
    result = model.transcribe(audio_path, verbose=False)

    lines = []
    for segment in result["segments"]:
        timestamp = format_timestamp(segment["start"])
        content = segment["text"].strip()
        lines.append(f"{timestamp} {content}")

    return "\n".join(lines)


def main():
    enlaces_file = os.path.join(BASE_DIR, "enlaces.txt")
    output_file = os.path.join(BASE_DIR, "transcripts_ia.txt")

    if not os.path.exists(enlaces_file):
        print(f"Error: No se encontró {enlaces_file}")
        return

    with open(enlaces_file, "r", encoding="utf-8") as f:
        urls = [
            line.strip()
            for line in f
            if "youtube.com" in line or "youtu.be" in line
        ]

    print(f"Procesando {len(urls)} vídeos con Whisper...")

    with open(output_file, "w", encoding="utf-8") as out:
        for i, url in enumerate(urls, 1):
            print(f"\n[{i}/{len(urls)}] Descargando audio de {url}")

            temp_audio = os.path.join(BASE_DIR, f"temp_audio_{i}.mp4")
            ydl_opts = {
                "format": "bestaudio[ext=m4a]/best[ext=mp4]/best",
                "outtmpl": temp_audio,
                "quiet": True,
            }

            try:
                with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                    ydl.download([url])

                transcript = transcribe_with_whisper(temp_audio)

                out.write(f"--- Video {i}: {url} ---\n")
                out.write(f"{transcript}\n\n")
                print("  -> Transcripción completada.")

                os.remove(temp_audio)
            except Exception as e:
                print(f"  -> Error: {e}")

    print(f"\n¡Listo! Transcripciones en: {output_file}")


if __name__ == "__main__":
    main()
