# Casos de Uso: Conductor Validator - Validación de Artefactos del Proyecto

Esta skill valida la integridad, completitud y corrección de los artefactos de un proyecto gestionado con Conductor. Se utiliza después de la configuración inicial, al diagnosticar problemas de estructura o antes de comenzar una implementación para asegurar que todo el contexto técnico y de producto necesario está presente y bien formateado.

### 1. Verificación de Integridad tras la Configuración Inicial
> *"Acabo de inicializar Conductor en este nuevo repositorio. Ejecuta el **conductor-validator** para asegurar que todos los archivos requeridos (`index.md`, `product.md`, `tech-stack.md`, `workflow.md`, `tracks.md`) están presentes y siguen el formato correcto."*

### 2. Auditoría de Formato de Tareas y Marcadores
> *"Revisa los archivos de planificación (`plan.md`) de los tracks activos. Verifica que los **marcadores de estado** sean coherentes: `[ ]` para pendiente, `[~]` para en progreso y `[x]` para completado. Detecta cualquier desviación en la sintaxis que pueda confundir a las herramientas de automatización."*

### 3. Validación de Identificadores de Tracks
> *"Comprueba que todos los directorios dentro de `conductor/tracks/` sigan el **patrón de ID obligatorio**: `<tipo>_<nombre>_<AAAAMMDD>`. Identifica cualquier track que no cumpla con esta convención de nombrado y sugiéreme los cambios necesarios para cumplir con el estándar."*

### 4. Diagnóstico de Consistencia en Contexto de Proyecto
> *"Antes de empezar a programar la nueva funcionalidad, valida el **contexto del proyecto**. Asegúrate de que los requisitos definidos en `product.md` y la pila técnica en `tech-stack.md` son consistentes con el plan de implementación propuesto en el track actual."*

---

### 💡 Secretos del Validador de Conductor:
*   **La Estructura es Orden:** Una estructura de proyecto válida no es solo estética; es lo que permite que las herramientas de IA entiendan dónde buscar información y cómo reportar el progreso de forma fiable.
*   **Marcadores Estandarizados:** El uso de `[~]` para tareas en progreso es vital para saber exactamente en qué se está trabajando en un momento dado, evitando duplicidad de esfuerzos.
*   **Validación Preventiva:** Ejecuta el validador antes de cada gran fase de implementación. Solucionar un error de estructura ahora es infinitamente más fácil que corregir una cadena de archivos mal vinculados más tarde.
*   **Detección de Vacíos de Información:** El validador no solo mira el formato, sino también la completitud. Si un archivo como `workflow.md` está vacío o le falta información crítica sobre cómo desplegar, la skill te avisará para que lo completes.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Archivos validados:** `index.md`, `product.md`, `tech-stack.md`, `workflow.md`, `tracks.md`.
*   **Patrones verificados:** Estado de tareas (`[ ]`, `[~]`, `[x]`), IDs de tracks (`tipo_nombre_fecha`), y estructura de carpetas.
*   **Enfoque:** Calidad del contexto, consistencia de datos y estabilidad del flujo de trabajo.
