# Casos de Uso: Audio Transcriber

Esta skill permite convertir grabaciones de audio y vídeo en documentación profesional en formato Markdown, incluyendo resúmenes inteligentes, minutos de reunión y detección de hablantes.

### 1. Transcripción Básica y Reporte
> *"Transcribe el archivo de audio `reunion_equipo.mp3` y genera un reporte en Markdown. Incluye los metadatos como duración y número de hablantes detectados."*

### 2. Generación de Minutos de Reunión (Actas)
> *"He grabado una sesión de lluvia de ideas en `brainstorming.m4a`. Transcríbela y genera un acta de reunión que resuma los puntos clave, las decisiones tomadas y una lista de tareas (action items) con los responsables mencionados."*

### 3. Subtitulado de Vídeos
> *"Tengo un vídeo de una demo técnica en `demo_producto.mp4`. Necesito que extraigas el audio y generes los subtítulos en formato **SRT** y **VTT** para poder subirlos a la plataforma de vídeo."*

### 4. Resumen Ejecutivo de Largas Grabaciones
> *"Transcribe la grabación de la conferencia en `conferencia_keynote.wav` (dura 2 horas) y hazme un resumen ejecutivo de máximo 5 párrafos con los temas más importantes discutidos."*

### 5. Procesamiento por Lotes (Batch)
> *"Transcribe todos los archivos MP3 que se encuentran en la carpeta `grabaciones/entrevistas/`. Genera un archivo Markdown individual para cada entrevista."*

---

### 💡 Consejos para la transcripción de audio:
*   **Formatos Compatibles:** La skill soporta los formatos más comunes como **MP3, WAV, M4A, OGG, FLAC, WEBM y MP4**.
*   **Motores de Transcripción:** Utiliza motores potentes como **Faster-Whisper**, que es entre 4 y 5 veces más rápido que el estándar, permitiendo procesar archivos largos en pocos minutos.
*   **Diarización:** La skill puede identificar automáticamente cuántas personas están hablando en la grabación, lo cual es ideal para entrevistas o debates.
*   **Integración con LLM:** Puedes pedirle a Antigravity que mejore el resumen final utilizando modelos de lenguaje (como Claude o GPT) para que el acta de reunión sea aún más profesional y estructurada.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito y local**. No requiere suscripciones externas ni APIs de pago para la transcripción.
*   **Dependencias:** Requiere tener **Python** instalado en el sistema y herramientas como **FFmpeg**. La primera vez que se use, la skill ofrecerá instalar automáticamente las librerías necesarias (como `faster-whisper`).
*   **Privacidad:** Al procesarse de forma local en tu ordenador, el audio no se envía a servidores externos para su transcripción básica.


**¿Tienes alguna grabación que quieras transcribir ahora mismo? Solo dime la ruta del archivo.**
