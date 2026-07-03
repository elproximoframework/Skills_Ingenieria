import os
import re
import subprocess
import sys

# BASE_DIR y MAPEO_FILE se reemplazan al copiar el script al directorio del usuario
BASE_DIR = r"BASE_DIR_PLACEHOLDER"
MAPEO_FILE = r"MAPEO_FILE_PLACEHOLDER"

try:
    from static_ffmpeg import add_paths
    add_paths()
    HAS_FFMPEG = True
except ImportError:
    HAS_FFMPEG = False


def time_to_seconds(time_str):
    """Convierte MM:SS o HH:MM:SS a segundos."""
    parts = list(map(int, time_str.split(":")))
    if len(parts) == 2:
        return parts[0] * 60 + parts[1]
    elif len(parts) == 3:
        return parts[0] * 3600 + parts[1] * 60 + parts[2]
    return 0


def format_ffmpeg_time(seconds):
    """Convierte segundos a HH:MM:SS para ffmpeg."""
    h = seconds // 3600
    m = (seconds % 3600) // 60
    s = seconds % 60
    return f"{h:02}:{m:02}:{s:02}"


def sanitize_filename(name):
    """Limpia caracteres no permitidos en nombres de archivo."""
    name = (
        name.replace(" ", "_")
        .replace(":", "")
        .replace('"', "")
        .replace("á", "a")
        .replace("é", "e")
        .replace("í", "i")
        .replace("ó", "o")
        .replace("ú", "u")
        .replace("ñ", "n")
        .replace("·", "")
    )
    return re.sub(r"[^\w\-]", "", name)


def generar_clips():
    if not HAS_FFMPEG:
        print("Error: No se encontró 'static-ffmpeg'. Instala con: pip install static-ffmpeg")
        sys.exit(1)

    output_dir = os.path.join(BASE_DIR, "clips_guion")
    os.makedirs(output_dir, exist_ok=True)

    # Mapear vídeos existentes por número
    video_files = {}
    for f in os.listdir(BASE_DIR):
        lower = f.lower()
        if lower.startswith("video") and lower.endswith((".mp4", ".webm", ".mkv")):
            match = re.search(r"video(\d+)", lower)
            if match:
                num = int(match.group(1))
                video_files[num] = os.path.join(BASE_DIR, f)

    print(f"Vídeos encontrados: {sorted(video_files.keys())}")

    if not os.path.exists(MAPEO_FILE):
        print(f"Error: No se encontró {MAPEO_FILE}")
        return

    current_bloque = "Sin_Bloque"
    clip_count = 0

    # Regex para detectar bloques: ## BLOQUE N · TITULO
    re_bloque = re.compile(r"^##\s+(BLOQUE\s+\d+)", re.IGNORECASE)
    # Regex para detectar clips: Vídeo N [MM:SS → MM:SS] (acepta → o -)
    re_clip = re.compile(r"[Vv][íi]deo\s+(\d+)\s+\[([\d:]+)\s*[→\-]+\s*([\d:]+)\]")

    with open(MAPEO_FILE, "r", encoding="utf-8") as f:
        for line in f:
            bloque_match = re_bloque.search(line)
            if bloque_match:
                current_bloque = sanitize_filename(bloque_match.group(1))
                clip_count = 0
                print(f"\nProcesando {current_bloque}...")
                continue

            clips = re_clip.findall(line)
            for clip in clips:
                v_num = int(clip[0])
                start_str = clip[1]
                end_str = clip[2]

                if v_num not in video_files:
                    print(f"  [!] Video {v_num} no encontrado. Saltando {start_str}-{end_str}")
                    continue

                input_path = video_files[v_num]
                clip_count += 1
                output_filename = f"{current_bloque}_Clip_{clip_count}_V{v_num}.mp4"
                output_path = os.path.join(output_dir, output_filename)

                start_sec = time_to_seconds(start_str)
                end_sec = time_to_seconds(end_str)

                cmd = [
                    "ffmpeg",
                    "-ss", format_ffmpeg_time(start_sec),
                    "-to", format_ffmpeg_time(end_sec),
                    "-i", input_path,
                    "-c", "copy",
                    "-y",
                    output_path,
                ]

                print(f"  -> {output_filename} ({start_str} a {end_str})...")
                try:
                    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                except subprocess.CalledProcessError:
                    print(f"     [!] Reintentando con re-codificación...")
                    cmd_recode = [
                        "ffmpeg",
                        "-ss", format_ffmpeg_time(start_sec),
                        "-to", format_ffmpeg_time(end_sec),
                        "-i", input_path,
                        "-c:v", "libx264",
                        "-crf", "23",
                        "-preset", "veryfast",
                        "-c:a", "aac",
                        "-y",
                        output_path,
                    ]
                    try:
                        subprocess.run(cmd_recode, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                    except Exception as e:
                        print(f"     [ERROR] No se pudo generar {output_filename}: {e}")

    print(f"\n¡Clips generados en: {output_dir}")


if __name__ == "__main__":
    generar_clips()
