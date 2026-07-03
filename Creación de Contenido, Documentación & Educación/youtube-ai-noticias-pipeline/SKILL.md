---
name: youtube-ai-noticias-pipeline
description: "Pipeline completo para producir un vídeo semanal de noticias de Inteligencia Artificial (OpenAI, Google DeepMind, Anthropic, Meta, NVIDIA, etc.): descarga vídeos (Video1, Video2...), transcribe con Whisper AI, busca en la web las noticias de IA más importantes de la semana, genera un informe semanal enriquecido en Markdown, crea guion divulgativo en Español de España, lo divide en partes, genera audio con ElevenLabs, mapea el guion a fragmentos de vídeo y produce clips con ffmpeg. USAR SIEMPRE cuando el usuario pegue enlaces de YouTube junto a palabras como IA, inteligencia artificial, OpenAI, ChatGPT, LLM, prompt engineering, noticias de tecnología, o mencione el canal 'El Próximo Framework' en contexto de noticias de IA."
category: content
risk: safe
source: community
tags: "[ia, inteligencia-artificial, openai, anthropic, google-deepmind, youtube, whisper, elevenlabs, ffmpeg, pipeline, noticias-tecnologia]"
date_added: "2026-03-27"
---
# youtube-ai-noticias-pipeline

## Propósito

Pipeline automatizado de 10 pasos para producir un vídeo semanal sobre **Inteligencia Artificial** a partir de una lista de URLs de YouTube. Incluye búsqueda web automática de noticias de la semana para enriquecer el informe más allá de lo cubierto en los vídeos.

Cubre: OpenAI (GPT, Sora), Anthropic (Claude), Google DeepMind (Gemini), Meta AI (Llama), Microsoft (Copilot), NVIDIA, Tesla (FSD/Optimur), Apple Intelligence, Hugging Face, Mistral AI, y cualquier otro avance relevante en el sector de la IA.

## Cuándo Activar

Activar este skill cuando el usuario:

- Pegue URLs de YouTube sobre novedades en IA o LLMs.
- Diga frases como "pipeline de IA", "informe semanal de IA", "noticias de inteligencia artificial", "procesar vídeos de IA", "el sector de la IA esta semana", "resumen de IA".
- Quiera un informe que cubra múltiples empresas y laboratorios de investigación de IA.
- Mencione el canal "El Próximo Framework" en contexto de noticias de IA.

---

## Paso 0: Recopilar Información Inicial

Preguntar al usuario todo en una sola vez:

```
Para ejecutar el pipeline de IA necesito:

1. **Directorio base** (base_dir): carpeta donde se guardarán todos los archivos.
   Ejemplo: D:\YoutubeAI\Noticias\Semana12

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

Si en el directorio hay archivo con enlaces de noticias lee las noticias de esos enlaces. si no Usar la herramienta **WebSearch** para buscar las noticias más importantes de Inteligencia Artificial en los últimos 7 días. Realizar varias búsquedas para cubrir distintas áreas:

Búsquedas sugeridas (adaptar la fecha a la semana actual):

- `"AI news this week" site:theverge.com OR site:techcrunch.com OR site:wired.com`
- `"noticias inteligencia artificial semana" OR "nuevo modelo IA" últimos 7 días`
- `"OpenAI news" OR "ChatGPT update" this week`
- `"Google DeepMind Gemini news" this week`
- `"Anthropic Claude news" this week`
- `"Meta AI Llama news" this week`
- `"NVIDIA AI news" OR "AI hardware" this week`
- `"AI regulation" OR "AI ethics" this week`

Recopilar los titulares, fechas y resúmenes encontrados en una lista interna de "noticias web" antes de continuar.

### Fase B — Generación del informe combinado

Leer `<base_dir>/transcripts_ia.txt` y combinar con las noticias encontradas en la web para generar el informe completo usando el siguiente prompt:

`resources/promptInforme.md` (especializado para IA)

---

Guardar el resultado en `<base_dir>/informe_semanal.md`.

```
✅ [4/10] Informe semanal generado en informe_semanal.md
         (Fuentes: N transcripciones + noticias web de los últimos 7 días)
```

---

## Paso 5: Generar Guion del Vídeo

Leer `<base_dir>/informe_semanal.md` y generar el guion con

el siguiente prompt: `resources/promptGuion.md` (especializado para IA)

Te dejo las mejoras practicas de elevenlabs para realizar el guion que luego sera procesado por elevenlabs para generar el audio : `resources/bestPracticesElevenLabs.md`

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
  - guion_parte_02_openai.md (4003 chars)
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
## BLOQUE 1 · Introducción y contexto global de IA

Párrafo 1 del guion sobre [tema]...
Vídeo 2 [01:22 → 01:45] Vídeo 5 [03:10 → 03:35]

Párrafo 2 del guion sobre [tema]...
Vídeo 1 [05:00 → 05:20]

## BLOQUE 2 · Novedades en OpenAI y LLMs

Párrafo 3 del guion sobre [tema]...
Vídeo 3 [02:15 → 02:40]
```

Criterios:

- Priorizar momentos donde el vídeo muestra lo que el guion describe (demos, interfaces, presentaciones).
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
# Metadatos YouTube — Semana [N] - Noticias IA

## Propuestas de Título (elige una)

1. [Título llamativo, 60-70 chars, incluye el modelo o empresa más importante de la semana]
2. [Variante con dato concreto, ej: "Lo que OpenAI no te contó sobre GPT-5"]
3. [Variante más editorial/reflexiva sobre el futuro de la IA]

## Descripción (máx. 5000 chars)

[Descripción de 300-500 palabras que:
- Resume los temas principales (Nuevos modelos, regulaciones, hardware)
- Incluye timestamps de secciones si hay más de 3 bloques
- Menciona las empresas cubiertas (OpenAI, Google, Meta, etc.)
- Llama a suscribirse y comentar
- Menciona el canal "El Próximo Framework"]

## Tags

ia, inteligencia artificial, noticias ia, llm, openai, chatgpt, gpt-4, claude, gemini, google deepmind, meta ai, llama 3, san francisco tech, silicion valley, hardware ia, nvidia, [tags específicos de las noticias de la semana], el próximo framework, divulgación tecnológica, ia hoy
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
