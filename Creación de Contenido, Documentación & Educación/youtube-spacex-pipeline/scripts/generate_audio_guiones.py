import os
import glob
import sys

# Configuración — se reemplaza al copiar el script al directorio del usuario
API_KEY = "sk_242a7d64dc6a79ac76866dd277748673a3080326f22d1c3c"
VOICE_ID = "TX3LPaxmHKxFdv7VOQHJ"
MODEL_ID = "eleven_v3"

# Directorio donde están los guion_parte_*.md
BASE_DIR = r"BASE_DIR_PLACEHOLDER"

try:
    from elevenlabs.client import ElevenLabs
except ImportError:
    print("Error: No se encontró la librería elevenlabs.")
    print("Ejecuta: pip install elevenlabs")
    sys.exit(1)

client = ElevenLabs(api_key=API_KEY)


def generate_audio():
    pattern = os.path.join(BASE_DIR, "guion_parte_*.md")
    script_files = sorted(glob.glob(pattern))

    if not script_files:
        print(f"No se encontraron archivos guion_parte_*.md en {BASE_DIR}")
        return

    print(f"Procesando {len(script_files)} partes del guion...")

    for script_file in script_files:
        output_file = script_file.replace(".md", ".mp3")

        if os.path.exists(output_file):
            print(f"  Saltando {os.path.basename(script_file)} (MP3 ya existe).")
            continue

        print(f"  Generando audio: {os.path.basename(script_file)}...")

        try:
            with open(script_file, "r", encoding="utf-8") as f:
                content = f.read()

            audio = client.text_to_speech.convert(
                text=content,
                voice_id=VOICE_ID,
                model_id=MODEL_ID,
                output_format="mp3_44100_128",
            )

            with open(output_file, "wb") as f:
                for chunk in audio:
                    f.write(chunk)

            print(f"  ✓ Guardado: {os.path.basename(output_file)}")
        except Exception as e:
            print(f"  ✗ Error en {os.path.basename(script_file)}: {e}")

    print("\n¡Proceso completado!")


if __name__ == "__main__":
    generate_audio()
