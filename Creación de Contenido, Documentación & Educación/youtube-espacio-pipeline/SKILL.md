---
name: youtube-espacio-pipeline
description: "Pipeline completo para producir un vídeo semanal del sector espacial en general (NASA, ESA, SpaceX, China/CNSA, Roscosmos, ISRO, Blue Origin, etc.): descarga vídeos (Video1, Video2...), transcribe con Whisper AI, busca en la web las noticias espaciales más importantes de la semana, genera un informe semanal enriquecido en Markdown, crea guion divulgativo en Español de España, lo divide en partes, genera audio con ElevenLabs, mapea el guion a fragmentos de vídeo y produce clips con ffmpeg. USAR SIEMPRE cuando el usuario pegue enlaces de YouTube junto a palabras como espacio, sector espacial, cohetes, NASA, ESA, China espacial, informe espacial, pipeline espacial, noticias del espacio, o mencione el canal 'El Próximo Framework en el Espacio' en contexto no exclusivo de SpaceX."
category: content
risk: safe
source: community
tags: "[espacio, youtube, whisper, elevenlabs, ffmpeg, pipeline, nasa, esa, cnsa, spacex, cohetes, noticias-espaciales]"
date_added: "2026-03-21"
---
# youtube-espacio-pipeline

## Propósito

Pipeline automatizado de 10 pasos para producir un vídeo semanal del **sector espacial global** a partir de una lista de URLs de YouTube. Incluye búsqueda web automática de noticias de la semana para enriquecer el informe más allá de lo cubierto en los vídeos.

Cubre: NASA, ESA, SpaceX, CNSA (China), Roscosmos, ISRO, JAXA, Blue Origin, Rocket Lab, ULA, Arianespace, y cualquier otra agencia o empresa del sector.

## Cuándo Activar

Activar este skill cuando el usuario:

- Pegue URLs de YouTube sobre el sector espacial en general (no exclusivamente SpaceX).
- Diga frases como "pipeline espacial", "informe semanal del espacio", "noticias del espacio", "procesar vídeos de espacio", "sector espacial esta semana", "noticias China espacio", "resumen espacial".
- Quiera un informe que cubra múltiples agencias y empresas espaciales.
- Mencione el canal "El Próximo Framework en el Espacio" en contexto de noticias generales del sector.

---

## Paso 0: Recopilar Información Inicial

Preguntar al usuario todo en una sola vez:

```
Para ejecutar el pipeline necesito:

1. **Directorio base** (base_dir): carpeta donde se guardarán todos los archivos.
   Ejemplo: D:\YoutubeEspacial\Sector\Semana12

2. **URLs de YouTube**: lista de vídeos a procesar (una por línea).

3. **ElevenLabs API Key**: para generar el audio del guion.
   (Si ya está configurada en generate_audio_guiones.py, puedes omitirla)

4. **ElevenLabs Voice ID**: ID de la voz a usar.
   (Por defecto: TX3LPaxmHKxFdv7VOQHJ — puedes cambiarlo)

5. **¿Ejecutar todos los pasos o solo algunos?**
   (Escribe los números: 1 2 3 4 5 6 7 8 9 10 — o "todos")
```

Confirmar el plan con el usuario antes de ejecutar.

---

## Paso 1: Guardar URLs en enlaces.txt

Crear el directorio base si no existe y guardar las URLs en `enlaces.txt`:

```bash
mkdir -p "<base_dir>"
```

Crear `<base_dir>/enlaces.txt` con una URL por línea.

```
✅ [1/10] enlaces.txt creado con N vídeos.
```

---

## Paso 2: Transcribir Audio con Whisper IA

Crear `<base_dir>/descargar_transcripts_ia.py` con el contenido de `scripts/descargar_transcripts_ia.py`, reemplazando `BASE_DIR_PLACEHOLDER` por el directorio real del usuario.

Ejecutar:

```bash
cd "<base_dir>" && python descargar_transcripts_ia.py
```

**Resultado:** `<base_dir>/transcripts_ia.txt` con transcripciones y marcas de tiempo `[MM:SS]`.

Si faltan dependencias:

```
pip install yt-dlp openai-whisper static-ffmpeg
```

```
✅ [2/10] Transcripciones generadas en transcripts_ia.txt
```

---

## Paso 3: Descargar Vídeos (Video1, Video2...)

Crear `<base_dir>/descargar_videos_pro.py` con el contenido de `scripts/descargar_videos_pro.py`, reemplazando `BASE_DIR_PLACEHOLDER` por el directorio real. Los vídeos se guardan como `Video1.mp4`, `Video2.mp4`, etc.

Ejecutar:

```bash
cd "<base_dir>" && python descargar_videos_pro.py
```

```
✅ [3/10] Vídeos descargados como Video1, Video2...
```

---

## Paso 4: Generar Informe Semanal Enriquecido

Este paso tiene **dos fases**:

### Fase A — Búsqueda web de noticias de la semana

Si en el directorio hay archivo con enlaces de noticias lee las noticias de esos enlaces. ademas busca nuevas noticias: Usar la herramienta **WebSearch** para buscar las noticias más importantes del sector espacial en los últimos 7 días. Realizar varias búsquedas para cubrir distintas áreas:

Búsquedas sugeridas (adaptar la fecha a la semana actual):

- `"space news this week" site:spacenews.com OR site:nasaspaceflight.com`
- `"noticias espacio semana" OR "lanzamiento cohete" últimos 7 días`
- `"China space" OR "CNSA launch" this week`
- `"NASA news" this week`
- `"ESA news" this week`
- `"SpaceX launch" this week`
- `"Rocket Lab" OR "Blue Origin" OR "ISRO" this week`

Recopilar los titulares, fechas y resúmenes encontrados en una lista interna de "noticias web" antes de continuar.

### Fase B — Generación del informe combinado

Leer `<base_dir>/transcripts_ia.txt` y combinar con las noticias encontradas en la web para generar el informe completo usando el siguiente prompt:

/resouces/promptInforme.md

---

Guardar el resultado en `<base_dir>/informe_semanal.md`.

```
✅ [4/10] Informe semanal generado en informe_semanal.md
         (Fuentes: N transcripciones + noticias web de los últimos 7 días)
```

---

## Paso 5: Generar Guion del Vídeo

Leer `<base_dir>/informe_semanal.md` y generar el guion con

el siguiente prompt: /resources/promptGuion.md

Te dejo las mejoras practicas de elevenlabs para realizar el guion que luego sera procesado por elevenlabs para generar el audio : /resources/bestPracticesElevenLabs.md

---

Guardar en `<base_dir>/guion_completo.md`.

```
✅ [5/10] Guion generado en guion_completo.md
```

---

## Paso 6: Dividir el Guion en Partes (~4000 caracteres)

Leer `<base_dir>/guion_completo.md` y dividirlo en archivos separados:

- Cada archivo: ~4000 caracteres.
- Siempre terminar en párrafo completo.
- Nombre descriptivo por parte.

Nombrar como:

- `<base_dir>/guion_parte_01_<nombre>.md`
- `<base_dir>/guion_parte_02_<nombre>.md`
- etc.

```
✅ [6/10] Guion dividido en N partes:
  - guion_parte_01_apertura.md (3991 chars)
  - guion_parte_02_starship.md (4003 chars)
  ...
```

---

## Paso 7: Generar Audio con ElevenLabs

Crear `<base_dir>/generate_audio_guiones.py` con el contenido de `scripts/generate_audio_guiones.py`, actualizando `API_KEY`, `VOICE_ID` y `BASE_DIR_PLACEHOLDER`.

Ejecutar:

```bash
cd "<base_dir>" && python generate_audio_guiones.py
```

Si falta la dependencia:

```
pip install elevenlabs
```

```
✅ [7/10] Audio generado para N partes del guion.
```

---

## Paso 8: Generar MapeoGuion.md (Guion → Fragmentos de Vídeo)

Analizar en paralelo `transcripts_ia.txt` y `guion_completo.md`.

Para cada párrafo del guion, identificar qué fragmento(s) de los vídeos originales muestran imágenes relevantes.

**Formato de salida** (`<base_dir>/MapeoGuion.md`):

```markdown
## BLOQUE 1 · Introducción y contexto global

Párrafo 1 del guion sobre [tema]...
Vídeo 2 [01:22 → 01:45] Vídeo 5 [03:10 → 03:35]

Párrafo 2 del guion sobre [tema]...
Vídeo 1 [05:00 → 05:20]

## BLOQUE 2 · NASA y misiones actuales

Párrafo 3 del guion sobre [tema]...
Vídeo 3 [02:15 → 02:40]
```

Criterios:

- Priorizar momentos donde el vídeo muestra lo que el guion describe.
- Cada clip: entre 15 y 40 segundos.
- Un párrafo puede tener 1 a 3 clips de diferentes vídeos.
- Si no hay imágenes relevantes, omitir la referencia para ese párrafo.

```
✅ [8/10] MapeoGuion.md generado.
```

---

## Paso 9: Adaptar MapeoGuion.md para generar_clips_guion.py

El script `generar_clips_guion.py` espera este formato exacto:

```markdown
## BLOQUE N · TITULO DEL BLOQUE

Vídeo N [MM:SS → MM:SS]
Vídeo N [MM:SS → MM:SS]
```

Verificar que `MapeoGuion.md` cumple este formato. Si no, generar `<base_dir>/MapeoGuion_clips.md` con solo los headers de bloque y las líneas `Vídeo N [MM:SS → MM:SS]`.

Crear `<base_dir>/generar_clips_guion.py` con el contenido de `scripts/generar_clips_guion.py`, actualizando `BASE_DIR_PLACEHOLDER` y `MAPEO_FILE_PLACEHOLDER`.

```
✅ [9/10] MapeoGuion listo para generar_clips_guion.py.
    Para generar los clips: python generar_clips_guion.py
```

---

## Paso 10: Generar Metadatos para YouTube

Leer `informe_semanal.md` y `guion_completo.md` y generar `<base_dir>/youtube_metadata.md`:

```markdown
# Metadatos YouTube — Semana [N]

## Propuestas de Título (elige una)

1. [Título llamativo, 60-70 chars, incluye el evento más importante de la semana]
2. [Variante con dato concreto, ej: "El lanzamiento de China que nadie vio"]
3. [Variante más editorial/reflexiva]

## Descripción (máx. 5000 chars)

[Descripción de 300-500 palabras que:
- Resume los temas principales
- Incluye timestamps de secciones si hay más de 3 bloques
- Menciona las agencias/empresas cubiertas
- Llama a suscribirse y comentar
- Menciona el canal "El Próximo Framework en el Espacio"]

## Tags

espacio, sector espacial, noticias espaciales, cohetes, spacex, nasa, esa, china espacio, cnsa, starship, starlink, cohete, lanzamiento, astronautas, [tags específicos de las noticias de la semana], el próximo framework en el espacio, divulgación espacial, espacio esta semana
```

```
✅ [10/10] youtube_metadata.md generado.

Pipeline completado. Archivos generados en <base_dir>:
  - enlaces.txt
  - transcripts_ia.txt
  - informe_semanal.md        (transcripciones + noticias web)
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

## Scripts de Referencia

- `scripts/descargar_transcripts_ia.py` — Descarga audio y transcribe con Whisper
- `scripts/descargar_videos_pro.py` — Descarga vídeos como Video1, Video2...
- `scripts/generate_audio_guiones.py` — Genera MP3 con ElevenLabs desde guion_parte_*.md
- `scripts/generar_clips_guion.py` — Corta clips de vídeo según MapeoGuion.md
