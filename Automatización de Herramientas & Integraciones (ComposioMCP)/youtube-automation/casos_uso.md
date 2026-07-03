# Casos de Uso: YouTube Automation

Aquí tienes ejemplos de **prompts** para la skill de **YouTube Automation**. Con ella puedes gestionar tu canal, buscar contenido y analizar estadísticas de forma automatizada.

### 1. Gestión de Canal y Carga de Vídeos (Creadores)
> *"Sube el vídeo que tengo en `C:\Videos\tutorial_ia.mp4` a mi canal de YouTube. Ponle de título **'Cómo usar IA en 2024'**, añade una descripción detallada con los capítulos y usa los tags: 'IA', 'Tecnología', 'Automatización'. Configúralo como **privado** por ahora."*

### 2. Búsqueda y Curación de Contenido
> *"Busca los 5 vídeos más recientes sobre **'Lanzamientos de SpaceX'** que sean de tipo vídeo (no canales). Dame el título, el nombre del canal y el ID de cada vídeo para que pueda revisarlos luego."*

### 3. Análisis de Estadísticas (Analytics)
> *"Obtén las estadísticas actuales del canal con el handle **'@MiraHistoria'**. Quiero saber el número total de suscriptores, cuántas visualizaciones acumuladas tiene y el total de vídeos subidos hasta la fecha."*

### 4. Organización de Playlists
> *"Crea una nueva lista de reproducción llamada **'Curso de Python Avanzado'**. Luego, busca en mi canal los vídeos que tengan 'Python' en el título y añádelos todos a esta nueva playlist."*

### 5. Interacción y Comentarios
> *"Lista los últimos 10 comentarios del vídeo con ID `dQw4w9WgXcQ`. Si hay algún comentario que pregunte por 'precio' o 'coste', avísame para que pueda responderle personalmente."*

---

### 💡 Consejos para la automatización de YouTube:
*   **IDs de Vídeos/Canales:** YouTube usa IDs específicos (ej. `UC...` para canales, `PL...` para playlists). Si no los conoces, no te preocupes; puedes pedirle a Antigravity que primero busque el canal o vídeo por su nombre o "handle" (ej. `@google`).
*   **Cuotas de la API:** Cargar vídeos consume mucha "cuota" diaria de la API de YouTube. Es mejor usar prompts para actualizar metadatos (título/descripción) de vídeos ya subidos si quieres ahorrar recursos.
*   **Formatos de Tiempo:** Cuando analices la duración de vídeos, recuerda que YouTube los devuelve en formato ISO 8601 (ej. `PT4M13S` para 4 minutos y 13 segundos). Antigravity puede traducirte esto a lenguaje natural.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** Gratuito (requiere canal de YouTube activo).
*   **Conexión:** Utiliza el servidor **Rube MCP (Composio)** mediante el toolkit de YouTube. Requiere validación Google OAuth al primer uso.
*   **Límites:** Ten en cuenta que la API de YouTube tiene cuotas diarias (subir vídeos consume más cuota que buscar o listar).

