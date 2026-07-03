# Casos de Uso: Instagram Automation - Gestión de Contenido y Análisis vía MCP

Esta skill permite automatizar la presencia en Instagram para cuentas de Negocios (Business) o Creadores utilizando el toolkit de Composio a través de Rube MCP. Facilita la publicación de posts (imagen única o vídeo), la creación de carruseles, la gestión de comentarios y el análisis de métricas (insights), permitiendo una gestión de redes sociales programática y eficiente.

### 1. Publicación Automatizada de Posts (Imagen y Vídeo)
> *"Utiliza la skill de **instagram-automation** para publicar una nueva imagen en nuestra cuenta de marca. Sube la imagen desde el URL público proporcionado, añade un pie de foto con hashtags relevantes y verifica que el contenedor de medios esté listo antes de realizar la publicación final. Si es un vídeo, asegúrate de esperar a que el procesamiento finalice antes de publicarlo."*

### 2. Creación de Carruseles de Multi-Contenido
> *"Crea un **carrusel de 5 imágenes** sobre nuestro último lanzamiento. Genera los contenedores individuales para cada imagen, crea el contenedor de carrusel agrupándolos todos, añade el texto descriptivo del carrusel y publícalo en la cuenta de usuario seleccionada. Esto nos permitirá mostrar el producto desde múltiples ángulos en un solo post."*

### 3. Análisis de Rendimiento y Obtención de Insights
> *"Analiza el impacto de nuestras últimas publicaciones de la semana. Obtén los **insights de medios** para los posts más recientes, filtrando por métricas de impresiones, alcance y engagement. Genera un reporte comparativo del rendimiento para identificar qué tipos de contenido están resonando mejor con nuestra audiencia."*

### 4. Control de Cuotas y Límites de Publicación
> *"Antes de iniciar nuestra campaña masiva de contenidos, verifica el **límite de publicación** actual para nuestra cuenta. Asegúrate de que no superemos el límite de 25 publicaciones en el periodo móvil de 24 horas establecido por Instagram, para evitar bloqueos temporales en la API."*

### 5. Monitorización de Comentarios e Interacción
> *"Obtén todos los **comentarios de la publicación** más reciente para realizar una auditoría de sentimiento. Lista los comentarios, identifica preguntas frecuentes de los usuarios y verifica el estado de los hijos en nuestros carruseles para asegurar que todo el contenido visual se esté mostrando correctamente a los seguidores."*

---

### 💡 Secretos de la Automatización con Instagram:
*   **URLs Públicos Obligatorios:** Las imágenes y vídeos que quieras publicar deben estar alojados en un URL público accesible vía HTTPS. Si usas enlaces temporales o protegidos por contraseña, la creación del contenedor de medios fallará.
*   **Publicación de Dos Fases:** La publicación en Instagram no es instantánea. Primero creas un "contenedor de medios" y luego, una vez que Instagram ha procesado el archivo, realizas la publicación definitiva (`publish`). Para vídeos, es vital verificar que el estado sea 'FINISHED' antes de intentar publicar.
*   **Cuenta Business/Creator Requerida:** Esta automatización solo funciona con cuentas profesionales de Instagram vinculadas a una página de Facebook. Las cuentas personales simples no son compatibles con la API de Graph de Instagram.
*   **Gestión de Límites:** Instagram es estricto con el spam. Tienes un límite de 25 posts cada 24 horas que se reinicia de forma continua (rolling). Verifica siempre tu cuota disponible mediante la herramienta de límites antes de programar ráfagas de contenido.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito** (requiere cuenta de Instagram Business o Creator).
*   **Conectividad:** Rube MCP (`https://rube.app/mcp`) añadido como servidor.
*   **Autenticación:** OAuth mediante `RUBE_MANAGE_CONNECTIONS` con el toolkit `instagram`.
*   **Capacidades:** Posts individuales, Carruseles (2-10 items), Insights (métricas), Comentarios y Límites de publicación.
*   **Enfoque:** Social Media Management, automatización de marketing y análisis de audiencia.
