# Casos de Uso: Concise Planning - Planificación Atómica y Accionable

Esta skill transforma una petición del usuario en un plan estructurado, claro y atómico mediante una lista de verificación (checklist). Está diseñada para minimizar la fricción inicial, realizando asunciones razonables para evitar preguntas innecesarias y proporcionando una hoja de ruta concreta que incluye el enfoque, el alcance y los pasos de validación.

### 1. Creación de una Hoja de Ruta para Tareas de Codificación
> *"Necesito implementar un sistema de carga de avatares de usuario. Utiliza la skill de **Concise Planning** para generar un plan de acción. Define el enfoque técnico, qué archivos estarán dentro y fuera del alcance, y crea una lista de 6 a 10 pasos atómicos (empezando por un verbo) para llevar a cabo la implementación y su posterior validación técnica."*

### 2. Definición del Alcance (In/Out) de una Tarea
> *"Ayúdame a planificar la actualización de la librería de autenticación. Genera un plan que aclare explícitamente qué queda **dentro del alcance** (ej. actualización de dependencias, cambios en el middleware de login) y qué queda **fuera** (ej. no tocar el proceso de registro ni la base de datos). Esto nos ayudará a mantener el foco y evitar el 'scope creep'."*

### 3. Planificación de Refactorizaciones Paso a Paso
> *"Queremos refactorizar el módulo de exportación de CSV. Crea un plan conciso que empiece por una fase de descubrimiento (inspeccionar el código actual), siga por pasos de implementación atómicos (ej. 'Extraer lógica de formateo a `utils.py`') y termine con una fase de validación obligatoria mediante pruebas unitarias."*

### 4. Resolución de Tareas con Mínima Intervención
> *"Planifica la corrección del fallo de visualización en el panel de administración. No me hagas preguntas si no son bloqueantes; realiza asunciones razonables basadas en la estructura del código actual (`README.md`, estilos globales) y preséntame directamente la lista de tareas ordenadas para solucionar el problema."*

---

### 💡 Secretos de la Planificación Concisa:
*   **Divide y Vencerás (Atomicidad):** Cada paso del plan debe ser una unidad lógica de trabajo que se pueda completar y verificar de forma independiente. Esto facilita el seguimiento del progreso y reduce la probabilidad de errores.
*   **Verbos de Acción:** Inicia cada tarea con un verbo claro (Añadir, Refactorizar, Verificar, Eliminar). Esto hace que el plan sea mucho más accionable y fácil de seguir para cualquier desarrollador (o para la propia IA).
*   **Fija los Límites (Scope):** Tan importante como saber qué vamos a hacer es definir qué NO vamos a hacer. El apartado "Out" del alcance es tu mejor aliada para evitar que una tarea sencilla se convierta en una reingeniería completa del sistema.
*   **Validación Integrada:** Un plan no está completo si no incluye cómo vamos a verificar que los cambios funcionan. Reserva siempre los últimos pasos para pruebas, comprobaciones de estilo o validaciones en el entorno de ejecución.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Estructura del plan:** Enfoque, Alcance (In/Out), Acciones Atómicas (6-10 ítems) y Preguntas Abiertas (máximo 3).
*   **Estilo:** Basado en comandos y verbos, directo al punto y orientado a resultados inmediatos.
*   **Enfoque:** Agilidad, claridad y minimización de la comunicación innecesaria.
