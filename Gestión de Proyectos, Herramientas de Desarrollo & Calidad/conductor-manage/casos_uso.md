# Casos de Uso: Conductor Track Manager - Gestión del Ciclo de Vida de Tareas

Esta skill gestiona el ciclo de vida completo de los "tracks" (vías de trabajo) de Conductor. Permite archivar, restaurar, eliminar, renombrar y limpiar artefactos huérfanos, asegurando que la estructura de gestión de tareas del proyecto se mantenga organizada y actualizada en todo momento.

### 1. Gestión del Ciclo de Vida de los Tracks
> *"Utiliza **conductor-manage** para archivar los tracks que ya han sido completados hace más de un mes. Mueve sus carpetas a la sección de archivo, actualiza el estado en `tracks.md` y asegúrate de que toda la metadata se preserve para futuras consultas."*

### 2. Restauración y Renombrado de Vías de Trabajo
> *"Necesitamos retomar el trabajo en la funcionalidad de 'exportación de datos', que estaba archivada. Utiliza esta skill para **restaurar el track**, renombrarlo a `feature_data_export_v2_20240315` para reflejar la nueva fase y actualizar el índice del proyecto Conductor."*

### 3. Limpieza de Artefactos Huérfanos
> *"Ejecuta una **operación de limpieza** en el directorio `conductor/`. Identifica cualquier artefacto o archivo de plan que no esté vinculado a un track activo en `tracks.md` y elimínalos para mantener el repositorio limpio. Pídeme confirmación antes de borrar cualquier archivo permanentemente."*

### 4. Auditoría de Estado de los Tracks
> *"Genera un **informe de estado** de todos los tracks de Conductor. Enumera cuáles están activos, cuáles en progreso (`[~]`) y cuáles completados (`[x]`). Ayúdame a identificar cuellos de botella mediante la revisión de las fechas de creación y última modificación de los metadatos de los tracks."*

---

### 💡 Secretos del Conductor Manager:
*   **Archivismo Disciplinado:** No borres lo que ya terminaste. Archivar permite mantener el historial de decisiones y código sin ensuciar la vista de trabajo actual. Es tu biblioteca de soluciones pasadas.
*   **Nomenclatura Semántica:** Sigue siempre el patrón `<tipo>_<nombre>_<AAAAMMDD>`. Esto hace que los tracks sean fáciles de ordenar, buscar e identificar por cualquier miembro del equipo o herramienta.
*   **Consistencia de Metadatos:** Cada vez que cambies el nombre o el estado de un track, asegúrate de que se refleje tanto en la carpeta física como en el archivo `tracks.md` y en los metadatos JSON correspondientes.
*   **Seguridad Ante Todo:** Antes de realizar operaciones de borrado masivo o limpieza, realiza siempre una copia de seguridad o asegúrate de que los cambios se puedan revertir fácilmente mediante Git.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Requisito previo:** Conductor debe estar inicializado en el repositorio (presencia de la carpeta `conductor/`).
*   **Entregables:** Actualización de `tracks.md`, renombrado de directorios, limpieza de archivos y reportes de estado.
*   **Enfoque:** Orden, trazabilidad y gestión profesional del flujo de trabajo.
