# Casos de Uso: Miro Automation - Gestión de Pizarras Digitales vía MCP

Esta skill permite automatizar las operaciones en pizarras digitales de Miro utilizando el toolkit de Composio a través de Rube MCP. Facilita la creación y navegación de tableros, la adición de elementos visuales (notas adhesivas, formas, marcos), la gestión de conexiones entre objetos y la colaboración en equipo, permitiendo estructurar ideas y flujos de trabajo de forma programática y visual.

### 1. Creación y Organización de Tableros Dinámicos
> *"Utiliza la skill de **miro-automation** para preparar la sesión de lluvia de ideas (brainstorming). Crea un nuevo tablero llamado 'Planificación Q4', añade un marco principal para organizar el contenido y coloca diez notas adhesivas de color amarillo distribuidas en el centro para que el equipo pueda empezar a trabajar de inmediato."*

### 2. Gestión Masiva de Elementos (Sticky Notes y Frames)
> *"Automatiza la carga de tareas en Miro. Obtén el ID del tablero de 'Backlog Operativo', utiliza la función de **creación por lotes (bulk)** para añadir cincuenta notas adhesivas basadas en nuestra lista de tareas pendientes y agrúpalas visualmente dentro de un marco (frame) llamado 'Prioridad Alta' para facilitar su revisión."*

### 3. Navegación e Inspección de Contenido en Pizarras
> *"Explora el contenido del tablero de 'Arquitectura de Sistema'. Lista todos los elementos de tipo 'shape' y 'text', identifica las notas que mencionan 'Seguridad' y extrae sus coordenadas de posición para añadir conectores visuales que enlacen estos conceptos con el diagrama central de forma automática."*

### 4. Colaboración y Gestión de Acceso de Invitados
> *"Gestiona el **acceso al tablero** del proyecto. Busca el tablero por su nombre, invita a los consultores externos mediante su correo electrónico asignándoles el rol de 'comentaristas' y verifica el listado de miembros actuales para asegurar que solo las personas autorizadas tengan acceso a la información sensible."*

### 5. Creación de Conexiones Visuales y Diagramas de Flujo
> *"Crea un **diagrama de flujo automatizado** en Miro. Identifica los elementos de origen y destino en el tablero mediante sus IDs, utiliza la herramienta de conectores para trazar líneas con flechas entre ellos y define un estilo visual consistente que represente fielmente la lógica de navegación de nuestra nueva aplicación móvil."*

---

### 💡 Secretos de la Automatización con Miro:
*   **Sistema de Coordenadas:** El origen (0,0) en Miro se encuentra en el centro exacto del tablero. El eje X aumenta hacia la derecha y el eje Y hacia abajo. Ten esto en cuenta al posicionar elementos para evitar que se superpongan accidentalmente.
*   **IDs de Tablero Mandatorios:** Virtualmente todas las operaciones requieren un ID de tablero (`board_id`). Nunca asumas un ID; resuélvelo siempre buscando por nombre al inicio de tu flujo de trabajo.
*   **Uso de Marcos (Frames):** Los marcos no son solo decorativos; actúan como contenedores lógicos. Los elementos dentro de un marco heredan su sistema de coordenadas relativo, lo que facilita mover grupos enteros de objetos sin perder su organización interna.
*   **Limitaciones de Bulk:** Aunque la creación masiva es más eficiente, tiene límites por petición. Si necesitas añadir cientos de elementos, divide la operación en bloques más pequeños para optimizar la velocidad de respuesta y evitar errores de tiempo de espera.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito** (requiere cuenta de Miro).
*   **Conectividad:** Rube MCP (`https://rube.app/mcp`) añadido como servidor.
*   **Autenticación:** OAuth mediante `RUBE_MANAGE_CONNECTIONS` con el toolkit `miro`.
*   **Capacidades:** Tableros, Notas Adhesivas, Marcos, Conectores, Colaboradores y Creación en Masa.
*   **Enfoque:** Ideación visual, diagramación de flujos y gestión colaborativa de proyectos.
