---
name: youtube-spacex-pipeline
description: "Pipeline completo para procesar vídeos de YouTube sobre SpaceX: descarga vídeos (Video1, Video2...), transcribe con Whisper AI, genera informe semanal en Markdown, crea guion divulgativo en Español de España, lo divide en partes, genera audio con ElevenLabs, mapea el guion a fragmentos de vídeo y produce clips con ffmpeg. USAR SIEMPRE cuando el usuario pegue enlaces de YouTube junto a palabras como SpaceX, pipeline, informe semanal, procesar vídeos, generar guion, transcripts IA, o mencione el canal 'El Próximo Framework en el Espacio'."
category: content
risk: safe
source: community
tags: "[spacex, youtube, whisper, elevenlabs, ffmpeg, pipeline, transcription, guion, video-editing]"
date_added: "2026-03-21"
---
# youtube-spacex-pipeline

## Propósito

Pipeline automatizado de 10 pasos para producir un vídeo semanal de SpaceX a partir de una lista de URLs de YouTube: transcribe el audio con Whisper IA, genera un informe periodístico extenso, escribe un guion divulgativo en español de España, divide el guion en partes de audio, genera los MP3 con ElevenLabs, y produce un mapeo de clips de vídeo listo para edición.

## Cuándo Activar

Activar este skill cuando el usuario:

- Pegue una lista de URLs de YouTube y mencione SpaceX, informe semanal o pipeline.
- Diga frases como "pipeline spacex", "procesar vídeos spacex", "generar informe spacex", "transcribir vídeos de spacex", "crear guion semanal".
- Mencione el canal "El Próximo Framework en el Espacio".
- Quiera ejecutar alguno de los pasos individuales del pipeline (transcripts, informe, guion, audio, clips).

---

## Paso 0: Recopilar Información Inicial

Antes de comenzar, preguntar al usuario lo siguiente (todo en una sola vez):

```
Para ejecutar el pipeline necesito:

1. **Directorio base** (base_dir): carpeta donde se guardarán todos los archivos.
   Ejemplo: D:\YoutubeEspacial\SpaceX\Semana7

2. **URLs de YouTube**: lista de vídeos a procesar (una por línea).

3. **ElevenLabs API Key**: para generar el audio del guion.
   (Si ya está configurada en generate_audio_guiones.py, puedes omitirla)

4. **ElevenLabs Voice ID**: ID de la voz a usar.
   (Por defecto: TX3LPaxmHKxFdv7VOQHJ — puedes cambiarlo)

5. **¿Ejecutar todos los pasos o solo algunos?**
   (Escribe los números: 1 2 3 4 5 6 7 8 9 10 — o "todos")
```

Una vez obtenida la información, confirmar el plan con el usuario antes de ejecutar.

---

## Paso 1: Guardar Enlacesen enlaces.txt

Crear el directorio base si no existe y guardar las URLs en `enlaces.txt`:

```bash
mkdir -p "<base_dir>"
```

Crear el archivo `<base_dir>/enlaces.txt` con una URL por línea.

Mostrar:

```
✅ [1/10] enlaces.txt creado con N vídeos.
```

---

## Paso 2: Transcribir Audio con Whisper IA

Copiar el script adaptado al directorio base y ejecutarlo.

**Crear** `<base_dir>/descargar_transcripts_ia.py` con el contenido del script de `scripts/descargar_transcripts_ia.py`, reemplazando la variable `BASE_DIR` por el directorio real del usuario.

Ejecutar:

```bash
cd "<base_dir>" && python descargar_transcripts_ia.py
```

**Resultado esperado:** `<base_dir>/transcripts_ia.txt` con las transcripciones de todos los vídeos con marcas de tiempo `[MM:SS]`.

Si falta alguna dependencia, indicar al usuario:

```
pip install yt-dlp openai-whisper static-ffmpeg
```

Mostrar:

```
✅ [2/10] Transcripciones generadas en transcripts_ia.txt
```

---

## Paso 3: Descargar Vídeos (Video1, Video2...)

Crear `<base_dir>/descargar_videos_pro.py` con el contenido del script `scripts/descargar_videos_pro.py`, reemplazando `BASE_DIR` por el directorio real. Los vídeos se nombran automáticamente `Video1.mp4`, `Video2.mp4`, etc.

Ejecutar:

```bash
cd "<base_dir>" && python descargar_videos_pro.py
```

Si falta `static-ffmpeg`, advertir que la calidad puede estar limitada a 720p.

Mostrar:

```
✅ [3/10] Vídeos descargados como Video1, Video2...
```

---

## Paso 4: Generar Informe Semanal en Markdown

Si en el directorio hay archivo con enlaces de noticias lee las noticias de esos enlaces. si no Usar la herramienta **WebSearch** para buscar las noticias más importantes del sector espacial en los últimos 7 días. Realizar varias búsquedas para cubrir distintas áreas:

Si en el directorio hay archivo que contiene la noticia lee la noticia.

Leer el contenido de `<base_dir>/transcripts_ia.txt`

Con toda la informacion generar el informe **directamente en esta conversación** usando el siguiente prompt:

/resouces/promptInforme.md

---

Guardar el resultado en `<base_dir>/informe_semanal.md`.

Mostrar:

```
✅ [4/10] Informe generado en informe_semanal.md
```

---

## Paso 5: Generar Guion del Vídeo en Markdown

Leer `<base_dir>/informe_semanal.md` y generar el guion **en esta conversación** usando el siguiente prompt: /resources/promptGuion.md

Te dejo las mejoras practicas de elevenlabs para realizar el guion que luego sera procesado por elevenlabs para generar el audio : /resources/bestPracticesElevenLabs.md

---

Guardar el resultado en `<base_dir>/guion_completo.md`.

Mostrar:

```
✅ [5/10] Guion generado en guion_completo.md
```

---

## Paso 6: Dividir el Guion en Partes (~4000 caracteres)

Leer `<base_dir>/guion_completo.md` y dividirlo en archivos separados:

- Cada archivo debe tener ~4000 caracteres.
- **Siempre terminar en un párrafo completo** (nunca cortar a mitad de párrafo).
- Dar un nombre descriptivo a cada parte basado en su contenido.

Nombrar los archivos como:

- `<base_dir>/guion_parte_01_<nombre>.md`
- `<base_dir>/guion_parte_02_<nombre>.md`
- etc.

Mostrar la lista de partes creadas con sus títulos y número de caracteres:

```
✅ [6/10] Guion dividido en N partes:
  - guion_parte_01_introduccion.md (3987 chars)
  - guion_parte_02_starship_vuelo.md (4021 chars)
  ...
```

---

## Paso 7: Generar Audio con ElevenLabs

Crear `<base_dir>/generate_audio_guiones.py` con el contenido del script `scripts/generate_audio_guiones.py`, actualizando `API_KEY` y `VOICE_ID` con los valores proporcionados por el usuario.

Ejecutar:

```bash
cd "<base_dir>" && python generate_audio_guiones.py
```

El script procesa todos los `guion_parte_*.md` y genera un `.mp3` por cada uno.

Si falta la dependencia:

```
pip install elevenlabs
```

Mostrar:

```
✅ [7/10] Audio generado para N partes del guion.
```

---

## Paso 8: Generar MapeoGuion.md (Guion → Fragmentos de Vídeo)

Analizar en paralelo:

- `<base_dir>/transcripts_ia.txt` (timestamps de cada vídeo)
- `<base_dir>/guion_completo.md` (contenido del guion)

Para cada párrafo del guion, identificar qué fragmento(s) de los vídeos originales muestran imágenes relevantes para ilustrarlo.

**Formato de salida** (`<base_dir>/MapeoGuion.md`):

```markdown
## BLOQUE 1 · Introducción y contexto

Párrafo 1 del guion sobre [tema]...
Vídeo 2 [01:22 → 01:45] Vídeo 5 [03:10 → 03:35]

Párrafo 2 del guion sobre [tema]...
Vídeo 1 [05:00 → 05:20]

## BLOQUE 2 · Starship y Super Heavy

Párrafo 3 del guion sobre [tema]...
Vídeo 3 [02:15 → 02:40] Vídeo 4 [07:30 → 07:55]
```

Criterios para el mapeo:

- Priorizar momentos donde el vídeo muestra lo que el guion describe.
- Cada sugerencia de clip debe durar entre 15 y 40 segundos.
- Un párrafo puede tener 1 a 3 clips de diferentes vídeos.
- Si no hay imágenes relevantes en ningún vídeo, omitir la referencia para ese párrafo.

Mostrar:

```
✅ [8/10] MapeoGuion.md generado con mapeo de párrafos a clips de vídeo.
```

---

## Paso 9: Adaptar MapeoGuion.md para generar_clips_guion.py

El script `generar_clips_guion.py` espera este formato exacto:

```markdown
## BLOQUE N · TITULO DEL BLOQUE

Vídeo N [MM:SS → MM:SS]
Vídeo N [MM:SS → MM:SS]
```

Verificar que `MapeoGuion.md` cumple este formato. Si el archivo del paso 8 ya lo cumple, confirmarlo. Si no, generar `<base_dir>/MapeoGuion_clips.md` con el formato correcto: solo los headers de bloque y las líneas `Vídeo N [MM:SS → MM:SS]`, sin texto de párrafos.

Crear `<base_dir>/generar_clips_guion.py` con el contenido del script `scripts/generar_clips_guion.py`, actualizando `BASE_DIR` y `mapeo_file`.

Mostrar:

```
✅ [9/10] MapeoGuion listo para generar_clips_guion.py.
    Para generar los clips: python generar_clips_guion.py
```

---

## Paso 10: Generar Metadatos para YouTube

Leer `<base_dir>/informe_semanal.md` y `<base_dir>/guion_completo.md` y generar `<base_dir>/youtube_metadata.md` con:

```markdown
# Metadatos YouTube — Semana [N]

## Propuestas de Título (elige una)

1. [Título llamativo, 60-70 chars, incluye "SpaceX" y algo de gancho]
2. [Variante con datos concretos del informe, ej: "Starship IFT-9"]
3. [Variante más editorial/opinión]

## Descripción (máx. 5000 chars)

[Descripción de 300-500 palabras que:
- Resume los temas principales del vídeo
- Incluye timestamps de las secciones si hay más de 3 bloques
- Llama a suscribirse y comentar
- Menciona el canal "El Próximo Framework en el Espacio"]

## Tags

spacex, starship, starlink, falcon 9, elon musk, [tags específicos de las noticias de la semana], espacio, cohetes, nasa, spacex noticias, starship prueba, el próximo framework en el espacio, noticias espaciales, divulgación espacial
```

Mostrar:

```
✅ [10/10] youtube_metadata.md generado.

Pipeline completado. Archivos generados en <base_dir>:
  - enlaces.txt
  - transcripts_ia.txt
  - informe_semanal.md
  - guion_completo.md
  - guion_parte_01_*.md ... guion_parte_N_*.md
  - *.mp3 (audio de cada parte)
  - MapeoGuion.md
  - MapeoGuion_clips.md (si fue necesario adaptar)
  - youtube_metadata.md
  - descargar_transcripts_ia.py
  - descargar_videos_pro.py
  - generate_audio_guiones.py
  - generar_clips_guion.py
```

---

## Dependencias Python

```bash
pip install yt-dlp openai-whisper static-ffmpeg elevenlabs
```

ffmpeg debe estar disponible en el PATH o instalado via `static-ffmpeg`.

## Scripts de Referencia

Los scripts Python de este skill están en `scripts/`. Consulta cada uno para entender sus parámetros antes de adaptarlos al directorio del usuario.

- `scripts/descargar_transcripts_ia.py` — Descarga audio y transcribe con Whisper
- `scripts/descargar_videos_pro.py` — Descarga vídeos como Video1, Video2...
- `scripts/generate_audio_guiones.py` — Genera MP3 con ElevenLabs desde guion_parte_*.md
- `scripts/generar_clips_guion.py` — Corta clips de vídeo según MapeoGuion.md
