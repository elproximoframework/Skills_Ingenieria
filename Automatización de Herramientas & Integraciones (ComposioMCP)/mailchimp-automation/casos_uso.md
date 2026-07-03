# Casos de Uso: Mailchimp Automation - Marketing por Correo Electrónico vía MCP

Esta skill permite automatizar flujos de trabajo de marketing por correo electrónico en Mailchimp utilizando el toolkit de Composio a través de Rube MCP. Facilita la creación y el envío de campañas, la gestión de audiencias y suscriptores, la segmentación y el análisis exhaustivo de rendimiento (aperturas, clics, rebotes), permitiendo una comunicación masiva personalizada y basada en datos.

### 1. Creación y Envío de Campañas de Email
> *"Utiliza la skill de **mailchimp-automation** para lanzar nuestra newsletter mensual. Crea una nueva campaña de tipo 'regular', selecciona la audiencia de 'Clientes VIP', establece el asunto 'Novedades de Mayo' y el remitente oficial. Configura el contenido HTML del correo, envía una prueba a 'marketing@empresa.com' para revisión y, una vez aprobado, envía la campaña inmediatamente."*

### 2. Gestión de Audiencias y Suscriptores (Upsert)
> *"Gestiona nuestra lista de suscriptores de forma inteligente. Busca si un usuario ya existe en la audiencia mediante su correo electrónico; si existe, actualiza sus campos de nombre y etiquetas; si es nuevo, añádelo con estado 'suscrito' y asígnale la etiqueta de 'Interesado en Producto X'. Utiliza el **hash MD5** del correo para realizar operaciones de actualización seguras."*

### 3. Análisis de Rendimiento y Reportes de Campaña
> *"Genera un reporte detallado de nuestra última campaña enviada. Obtén las estadísticas de **tasa de apertura y tasa de clics**, identifica quiénes fueron los suscriptores más activos y lista específicamente los enlaces que generaron más interés. Utiliza estos datos para segmentar a los usuarios que hicieron clic para nuestra próxima campaña de retargeting."*

### 4. Segmentación y Gestión de Grupos
> *"Organiza nuestra audiencia mediante segmentos. Lista todos los segmentos disponibles en la audiencia principal y realiza una **operación por lotes (batch)** para añadir o eliminar miembros de un segmento específico basado en su comportamiento de compra reciente, permitiendo una personalización extrema del contenido que recibirán."*

### 5. Programación de Campañas para el Futuro
> *"Prepara la campaña de promociones para el Black Friday. Crea la campaña, asigna el contenido visual y utiliza la función de **programación (scheduling)** para establecer la fecha y hora exacta de envío automática en el futuro, asegurando que el correo llegue a la bandeja de entrada de los clientes en el momento de máximo impacto."*

---

### 💡 Secretos de la Automatización con Mailchimp:
*   **Hash de Suscriptor Obligatorio:** Muchas operaciones requieren el `subscriber_hash`, que es el hash MD5 del correo electrónico en **minúsculas**. Genera este hash siempre antes de intentar actualizar o consultar la información de un miembro específico para evitar errores 404.
*   **Notación de Doble Guión Bajo:** Al configurar parámetros anidados en las herramientas (como el asunto o el remitente), utiliza la notación `__` (ej. `settings__subject__line`). Esto indica a la API cómo estructurar los datos del objeto correctamente.
*   **Porcentajes vs Fracciones:** En los reportes de analytics, las tasas de apertura y clics se proporcionan como fracciones decimales (0-1), no como porcentajes (0-100). Multiplica por 100 para obtener el valor porcentual legible para humanos.
*   **Cumplimiento Legal:** Todas las campañas enviadas mediante la API deben cumplir con las normativas (como el GDPR). Asegúrate de que tu contenido HTML incluya siempre los merge tags obligatorios para el pie de página (dirección física y link de desuscripción).

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito** (requiere cuenta de Mailchimp).
*   **Conectividad:** Rube MCP (`https://rube.app/mcp`) añadido como servidor.
*   **Autenticación:** OAuth mediante `RUBE_MANAGE_CONNECTIONS` con el toolkit `mailchimp`.
*   **Capacidades:** Campañas, Audiencias, Miembros, Segmentos, Reportes detallados y Programación.
*   **Enfoque:** Email marketing profesional, automatización de suscriptores y análisis de compromiso.
