# Casos de Uso: Asana Automation - Gestión de Tareas y Proyectos vía MCP

Esta skill permite automatizar operaciones en Asana utilizando el toolkit de Composio a través de Rube MCP. Permite gestionar tareas, proyectos, secciones, equipos y usuarios de forma programática, facilitando la creación de flujos de trabajo eficientes y la sincronización de datos entre Asana y otras herramientas sin necesidad de gestionar manualmente las claves de API.

### 1. Gestión Automatizada de Tareas
> *"Utiliza la skill de **asana-automation** para organizar el backlog. Busca todas las tareas pendientes en el espacio de trabajo 'Marketing', crea una nueva subtarea llamada 'Revisión final' para cada una de ellas asignándolas a 'ana@empresa.com' y establece la fecha de vencimiento para el próximo viernes."*

### 2. Creación y Organización de Proyectos
> *"Crea un **nuevo proyecto** llamado 'Lanzamiento Q3' en el espacio de trabajo activo. Divide el proyecto en tres secciones: 'Por hacer', 'En progreso' y 'Completado'. Duplica la estructura de tareas del proyecto 'Plantilla Base' para acelerar la configuración inicial y mueve las tareas críticas a la sección de 'Prioridad Alta'."*

### 3. Administración de Equipos y Miembros
> *"Obtén una lista de todos los equipos en el workspace de 'Desarrollo'. Lista los miembros del equipo 'Frontend' e identifica quién tiene más tareas asignadas en el proyecto actual. Añade a los nuevos empleados a los equipos correspondientes de forma automática basándote en su correo electrónico."*

### 4. Operaciones en Paralelo y Bulk
> *"Ejecuta una **operación masiva en paralelo** en Asana. Actualiza el estado de 20 tareas simultáneamente, añade etiquetas de 'Urgente' a todos los tickets de soporte abiertos y marca como completas aquellas tareas que hayan superado su fecha de vencimiento sin actividad reciente."*

### 5. Resolución de IDs y Navegación
> *"Resuelve el ID del workspace 'Global' y busca el proyecto 'Ventas 2024'. Una vez localizado, lista todas las secciones y las tareas contenidas en la sección 'Lead Acquisition'. Obtén el detalle completo de la tarea con el ID más reciente para generar un reporte de estado."*

---

### 💡 Secretos de la Automatización con Asana:
*   **Gestión de GIDs:** Todos los IDs en Asana (GIDs) se manejan como cadenas de texto (strings), no como números. Asegúrate de tratar estas referencias correctamente en tus flujos para evitar errores de tipo.
*   **Contexto de Workspace:** Casi todas las operaciones requieren un ID de espacio de trabajo (Workspace GID). Obtén este ID al inicio de tu sesión para que todas las búsquedas y creaciones posteriores sean precisas y rápidas.
*   **Paginación Inteligente:** Para listas extensas de tareas o proyectos, utiliza la paginación basada en cursor (`offset`). Verifica siempre si hay una `next_page` en la respuesta para procesar todos los elementos disponibles.
*   **Toolkit de Rube MCP:** Al añadir `https://rube.app/mcp` como servidor MCP, obtienes acceso instantáneo a las herramientas de Asana. Asegúrate de que la conexión esté en estado `ACTIVE` mediante OAuth antes de intentar realizar cualquier cambio en los datos.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito** (requiere cuenta de Asana).
*   **Conectividad:** Rube MCP (`https://rube.app/mcp`) añadido como servidor.
*   **Autenticación:** OAuth mediante `RUBE_MANAGE_CONNECTIONS` con el toolkit `asana`.
*   **Capacidades:** Tareas, Subtareas, Proyectos, Secciones, Equipos, Usuarios y Peticiones en Paralelo.
*   **Enfoque:** Productividad, automatización de flujos de trabajo y gestión de proyectos a escala.
