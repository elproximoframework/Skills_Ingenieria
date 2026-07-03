# Casos de Uso: Executing Plans - Ejecución Sistemática de Planes por Lotes

Esta skill se utiliza cuando ya existe un plan de implementación escrito y se debe ejecutar de forma metódica, ya sea en una sola sesión o a través de varias. Su principio fundamental es la ejecución por lotes (batches) con puntos de control (checkpoints) obligatorios, lo que permite revisiones arquitectónicas periódicas y asegura que el desarrollo no se desvíe de los objetivos iniciales.

### 1. Carga y Revisión Crítica de un Plan de Trabajo
> *"Inicia la ejecución del plan detallado en `IMPLEMENTATION.md`. Antes de tocar el código, utiliza la skill de **executing-plans** para realizar una revisión crítica: identifica posibles lagunas o ambigüedades en las instrucciones. Si todo está claro, anúncialo y prepárate para ejecutar el primer lote de tareas."*

### 2. Ejecución por Lotes de Tareas (Lote de 3)
> *"Comienza la implementación del **primer lote de 3 tareas** del plan. Marca cada tarea como 'en progreso', sigue los pasos detallados exactamente como se describen y ejecuta las verificaciones especificadas para cada unidad de trabajo. Al finalizar el lote, detente y reporta los resultados para mi revisión."*

### 3. Reporte de Progreso y Solicitud de Feedback
> *"He completado el lote de tareas número 2. Utiliza esta skill para mostrar qué se ha implementado, adjuntar las salidas de las verificaciones (logs de consola o resultados de tests) y notificar que estás **listo para recibir feedback**. No pases al siguiente lote hasta que yo haya validado los cambios actuales."*

### 4. Gestión de Bloqueos y Clarificaciones
> *"Si durante la ejecución de una tarea del lote encuentras un **bloqueo crítico** (una dependencia faltante o un test que falla repetidamente), detén la ejecución inmediatamente. No intentes adivinar la solución; genera un reporte conciso del problema y solicita una aclaración antes de continuar con el resto del plan."*

### 5. Finalización de la Rama de Desarrollo
> *"Una vez que todas las tareas del plan hayan sido completadas y verificadas, utiliza la skill necesaria para **finalizar la rama de desarrollo**. Esto incluye una verificación final de todos los tests del proyecto y la presentación de opciones para el merge o despliegue definitivo de la funcionalidad."*

---

### 💡 Secretos de la Ejecución Sistemática:
*   **Disciplina en los Lotes:** Ejecutar de 3 en 3 tareas es el equilibrio perfecto entre progreso y seguridad. Permite detectar errores arquitectónicos de forma temprana antes de que se propaguen a todo el sistema.
*   **Seguimiento Exacto:** El plan es tu mapa. Sigue las instrucciones al pie de la letra. Si crees que el plan está equivocado, no lo ignores; detente, repórtalo y pide permiso para actualizar el plan antes de seguir ejecutando.
*   **Verificación Continua:** No saltes los pasos de validación. Una tarea solo está "Hecha" si ha pasado los tests o verificaciones definidos en el plan original. La validación es el sello de garantía de tu código.
*   **Pausa y Reflexión:** Los puntos de control entre lotes son momentos para la reflexión técnica. Aprovecha estos momentos para evaluar si el enfoque sigue siendo el correcto o si es necesario reajustar los pasos futuros del plan basándote en lo aprendido durante la implementación.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Flujo:** Carga del plan, Revisión Crítica, Ejecución por lotes (Default: 3 tareas), Reporte de resultados, Aplicación de feedback y Finalización.
*   **Regla de oro:** Detenerse ante cualquier ambigüedad o fallo de verificación.
*   **Enfoque:** Rigor técnico, transparencia en el progreso y calidad garantizada por hitos.
