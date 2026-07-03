# Casos de Uso: Basecamp Automation - Gestión de Proyectos y Tareas vía MCP

Esta skill permite automatizar la gestión de proyectos en Basecamp utilizando el toolkit de Composio a través de Rube MCP. Facilita la creación de listas de tareas (to-dos), publicación de mensajes en el muro, gestión de acceso de personas y organización de grupos, permitiendo una colaboración fluida y centralizada sin salir del entorno de desarrollo.

### 1. Gestión Integral de Listas de Tareas (To-Dos)
> *"Utiliza la skill de **basecamp-automation** para organizar el trabajo en el proyecto 'Rediseño Web'. Crea una nueva lista de tareas llamada 'Fase de Desarrollo', añade tareas específicas como 'Implementar API' y 'Crear tests', asígnalas a los desarrolladores correspondientes con fechas de vencimiento y activa las notificaciones para el equipo."*

### 2. Comunicación en el Muro de Mensajes (Message Board)
> *"Publica un **mensaje de actualización de estado** en el muro del proyecto 'Lanzamiento App'. Utiliza formato HTML para destacar los hitos alcanzados esta semana, incluye una categoría para el mensaje y suscribe automáticamente a todos los miembros críticos del proyecto para que reciban la notificación de inmediato."*

### 3. Administración de Personas y Control de Acceso
> *"Gestiona el **acceso al proyecto**. Obtén la lista de personas visibles, resuelve los IDs de los nuevos consultores y concédeles acceso al proyecto 'Auditoría Q2'. Al mismo tiempo, revoca el acceso de los miembros que ya no forman parte del equipo para mantener la seguridad del espacio de trabajo."*

### 4. Organización Visual con Grupos de Tareas
> *"Organiza las tareas del backlog en el proyecto 'Marketing'. Crea **grupos de tareas codificados por colores** (ej. 'Prioridad Alta' en rojo, 'Baja' en azul) dentro de la lista principal. Mueve las tareas correspondientes a cada grupo para tener una visión clara y estructurada de la carga de trabajo visualmente."*

### 5. Exploración e Inspección de Proyectos
> *"Lista todos los proyectos activos en Basecamp e inspecciona el 'Dock' del proyecto 'Operaciones 2024'. Identifica los IDs de las herramientas integradas (todoset, message_board) para automatizar la extracción de tareas pendientes y generar un reporte consolidado de actividad para la dirección."*

---

### 💡 Secretos de la Automatización con Basecamp:
*   **IDs Enteros:** Todos los identificadores en Basecamp (bucket_id, todolist_id, person_id) son números enteros. Asegúrate de resolver siempre los nombres a IDs mediante las herramientas de búsqueda antes de realizar cualquier acción de escritura.
*   **HTML para Formato Rico:** A diferencia de otras herramientas que usan Markdown, Basecamp utiliza HTML para el texto enriquecido. Envuelve tus descripciones en etiquetas `<div>` y usa `<strong>` o `<ul>` para dar estructura a tus mensajes y tareas.
*   **Bucket_id vs Project_id:** En la API de Basecamp, `bucket_id` y `project_id` suelen referirse a la misma entidad. Si una herramienta pide `bucket_id`, utiliza el ID que obtuviste al listar proyectos.
*   **Estado Activo:** Al crear mensajes o proyectos, utiliza siempre `status="active"` para que sean visibles de inmediato. El uso de `status="draft"` puede causar errores de validación en algunos endpoints de la API.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito** (requiere cuenta de Basecamp).
*   **Conectividad:** Rube MCP (`https://rube.app/mcp`) añadido como servidor.
*   **Autenticación:** OAuth mediante `RUBE_MANAGE_CONNECTIONS` con el toolkit `basecamp`.
*   **Capacidades:** Tareas (To-dos), Mensajes, Personas, Grupos de tareas y Proyectos.
*   **Enfoque:** Colaboración en equipo, gestión visual de tareas y comunicación centralizada.
