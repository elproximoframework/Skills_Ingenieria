# Casos de Uso: ClickUp Automation - Gestión de Proyectos y Flujos de Trabajo vía MCP

Esta skill permite automatizar la gestión de proyectos en ClickUp utilizando el toolkit de Composio a través de Rube MCP. Facilita la creación y actualización de tareas, la navegación por la jerarquía del espacio de trabajo (Workspaces, Spaces, Folders, Lists), la gestión de comentarios y la administración de miembros del equipo, permitiendo centralizar la productividad y el seguimiento de tareas de forma programática.

### 1. Gestión Dinámica de Tareas y Subtareas
> *"Utiliza la skill de **clickup-automation** para gestionar el backlog. Crea una tarea principal llamada 'Lanzamiento v2.0' en la lista de 'Desarrollo', añade tres subtareas críticas, asígnalas a los desarrolladores del equipo y establece fechas de vencimiento precisas utilizando timestamps en milisegundos."*

### 2. Navegación por la Jerarquía del Espacio de Trabajo
> *"Explora la estructura de nuestro **Workspace**. Obtén los IDs de todos los espacios (Spaces) activos, lista las carpetas (Folders) dentro del espacio de 'Producto' y busca las listas que no están dentro de ninguna carpeta (folderless lists) para asegurar que todos los proyectos estén correctamente categorizados."*

### 3. Automatización de Comentarios y Feedback en Tareas
> *"Añade un **comentario de revisión** a la tarea 'Fix Bug #342'. Revisa los comentarios existentes para entender el contexto anterior, añade una sugerencia técnica, asigna el comentario al responsable del equipo para su aprobación y activa las notificaciones para todos los observadores de la tarea."*

### 4. Administración de Miembros y Utilización de Asientos
> *"Gestiona el **equipo en ClickUp**. Obtén el estado de utilización de los asientos (miembros vs invitados) en el Workspace, consulta los detalles de un usuario específico (si el plan es Enterprise) y lista los grupos de usuarios (Teams) para asegurar que los permisos de acceso sean los correctos en cada proyecto."*

### 5. Filtrado y Consultas Avanzadas de Tareas
> *"Realiza una **consulta filtrada** de tareas pendientes. Busca todas las tareas en la lista de 'Soporte' que tengan prioridad 'Urgente', incluyan la etiqueta 'bug' y venzan en las próximas 24 horas. Obtén los detalles completos de cada una para priorizar el trabajo del equipo de forma inmediata."*

---

### 💡 Secretos de la Automatización con ClickUp:
*   **Jerarquía de IDs:** ClickUp utiliza una jerarquía clara: Workspace (Team) > Space > Folder > List > Task. Cada nivel tiene un tipo de ID diferente (enteros para casi todo, strings alfanuméricos para las tareas). Asegúrate de resolverlos en orden descendente.
*   **Timestamps en Milisegundos:** A diferencia de otros sistemas que usan segundos, ClickUp requiere que las fechas de vencimiento (`due_date`) y de inicio se proporcionen en milisegundos desde el Unix Epoch. Multiplica tus segundos por 1000 antes de enviarlos.
*   **Estado Case-Sensitive:** El estado (`status`) de una tarea debe coincidir exactamente (incluyendo mayúsculas/minúsculas) con uno de los estados configurados en la lista de destino. Utiliza `CLICKUP_GET_LIST` para verificar los nombres oficiales de los estados.
*   **Prioridad Numérica:** La prioridad no es un texto, sino un número del 1 al 4, donde 1 representa "Urgente" y 4 representa "Baja". Asegúrate de mapear tus etiquetas de prioridad a estos valores para que ClickUp las reconozca correctamente.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito** (requiere cuenta de ClickUp).
*   **Conectividad:** Rube MCP (`https://rube.app/mcp`) añadido como servidor.
*   **Autenticación:** OAuth mediante `RUBE_MANAGE_CONNECTIONS` con el toolkit `clickup`.
*   **Capacidades:** Tareas, Subtareas, Espacios, Carpetas, Listas, Comentarios, Teams y Gestión de Asientos.
*   **Enfoque:** Productividad extrema, organización jerárquica y automatización de procesos de negocio.
