# Casos de Uso: Slack Automation - Gestión de Canales y Mensajería vía MCP

Esta skill permite automatizar las operaciones del espacio de trabajo de Slack utilizando el toolkit de Composio a través de Rube MCP. Facilita el envío de mensajes, la gestión de hilos (threads), la búsqueda de conversaciones, el manejo de canales y usuarios, y la interacción mediante reacciones (emojis), permitiendo una comunicación fluida y centralizada de forma programática.

### 1. Envío de Mensajes y Notificaciones Formateadas
> *"Utiliza la skill de **slack-automation** para enviar una actualización al canal '#proyectos'. Redacta un mensaje en formato Markdown con encabezados y bloques de código, menciona específicamente al responsable mediante su ID de usuario y asegúrate de que el mensaje se publique en el canal correcto resolviendo primero su nombre a un ID válido."*

### 2. Búsqueda Inteligente de Conversaciones y Archivos
> *"Busca en todo el espacio de trabajo mensajes que mencionen 'presupuesto' enviados por '@ana' durante el último mes. Filtra los resultados para incluir solo aquellos que tengan enlaces o archivos adjuntos, y extrae el contenido completo de los hilos de conversación relacionados para generar un resumen de la discusión técnica."*

### 3. Gestión de Hilos y Reacciones Automáticas
> *"Interactúa con los mensajes del canal '#soporte'. Localiza el ticket más reciente, añade una reacción de 'ojos' (:eyes:) para indicar que se está revisando y responde automáticamente en un **hilo (thread)** con un mensaje de confirmación, manteniendo la línea de tiempo principal del canal despejada."*

### 4. Administración de Canales, Usuarios y Grupos
> *"Obtén una lista completa de todos los canales públicos y privados del Workspace. Lista todos los miembros activos del equipo, identifica a qué grupos de usuarios pertenecen y genera un reporte de conectividad para asegurar que el bot tenga los permisos necesarios en cada conversación antes de iniciar flujos de automatización."*

### 5. Programación de Mensajes para el Futuro
> *"Programa un mensaje de recordatorio para la reunión de sincronización del próximo lunes a las 09:00 AM. Utiliza un **timestamp Unix** para definir el momento exacto de entrega, elige el canal de 'General' y asegúrate de que el contenido incluya el enlace a la videoconferencia y la agenda del día."*

---

### 💡 Secretos de la Automatización con Slack:
*   **Markdown sobre Bloques:** Para mensajes formateados, prefiere siempre el campo `markdown_text`. Es más robusto y fácil de generar que el sistema de Block Kit para la mayoría de las tareas de comunicación estándar.
*   **Menciones por ID:** Para mencionar a alguien de forma efectiva (que reciban la notificación), utiliza el formato `<@USER_ID>` en el texto del mensaje, no simplemente `@nombre_de_usuario`. Primero resuelve el nombre al ID mediante `SLACK_FIND_USERS`.
*   **Persistencia de Timestamps:** El timestamp (`ts`) de un mensaje es su identificador único. Si planeas responder en un hilo o editar el mensaje más tarde, guarda siempre el `ts` devuelto en la respuesta de la creación del mensaje.
*   **Paginación con Cursor:** Slack utiliza paginación basada en cursores. Asegúrate de seguir el `next_cursor` en las respuestas de listado (como `SLACK_LIST_ALL_USERS`) hasta que esté vacío para procesar la totalidad de los datos del Workspace.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito** (requiere cuenta de Slack).
*   **Conectividad:** Rube MCP (`https://rube.app/mcp`) añadido como servidor.
*   **Autenticación:** OAuth mediante `RUBE_MANAGE_CONNECTIONS` con el toolkit `slack`.
*   **Capacidades:** Mensajes, Hilos, Búsquedas con modificadores, Reacciones, Canales, Usuarios y Programación.
*   **Enfoque:** Comunicación empresarial, bot management y automatización de flujos de equipo.
