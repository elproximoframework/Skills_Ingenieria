# Casos de Uso: Sentry Commit Messages - Convenciones de Git

Esta skill debe usarse **SIEMPRE** al realizar commits de cambios de código. Asegura que los mensajes sigan las convenciones de Sentry y el formato de "Conventional Commits", incluyendo referencias a problemas (issues) y atribuciones de coautoría si interviene la IA. Su objetivo es mantener un historial de Git limpio, semántico y profesional.

### 1. Creación de Commits en Formato Convencional
> *"He terminado de implementar la nueva funcionalidad de alertas. Utiliza la skill de **commit** para realizar el cambio. El mensaje debe ser de tipo `feat(alerts)`, con un asunto en imperativo ('Add Slack thread replies'), un cuerpo que explique el **qué** y el **porqué**, y referencie el ticket `GH-1234` en el pie de página."*

### 2. Gestión de Ramas y Seguridad en Main
> *"Antes de hacer el commit, verifica en qué rama estamos. Si estoy en `main`, utiliza la skill de **create-branch** para crear una rama de funcionalidad primero. No realices commits directamente en la rama principal sin mi permiso explícito ni sin haber creado una rama de trabajo previa."*

### 3. Registro de Refactorizaciones y Arreglos de Errores
> *"Acabo de limpiar el código del módulo de validación. Realiza un commit de tipo `ref` con el mensaje 'Extract common validation logic to shared module'. Asegúrate de que el cuerpo del mensaje aclare que no hay cambios en el comportamiento y que el repositorio queda en un estado estable después de este cambio."*

### 4. Notificación de Cambios Rompedores (Breaking Changes)
> *"Estamos eliminando los endpoints antiguos de la versión 1. Realiza un commit de tipo `feat(api)!`. Incluye la marca `!` después del tipo y añade una sección `BREAKING CHANGE` en el pie de página detallando que los endpoints v1 ya no estarán disponibles. Referencia el ticket de Sentry `SENTRY-9999`."*

### 5. Atribución de Coautoría de IA
> *"Como los cambios han sido generados por Claude, asegúrate de incluir la línea `Co-Authored-By: Claude <noreply@anthropic.com>` en el footer del commit. No añadas otras frases como 'Generado por IA'; utiliza únicamente esta atribución estándar de Sentry."*

---

### 💡 Secretos de los Commits Profesionales:
*   **Qué y Por qué, no Cómo:** El código ya dice el "cómo". El mensaje del commit debe centrarse en explicar la motivación del cambio y qué problema está resolviendo. Esto es vital para futuros desarrolladores (o para ti mismo en 6 meses).
*   **Modo Imperativo:** Escribe el asunto como si estuvieras dando una orden al código: "Add feature" en lugar de "Added feature" o "Adds feature". Esto sigue la propia convención interna de Git de los commits generados automáticamente (ej. "Merge branch...").
*   **Commits Atómicos:** Cada commit debe representar un cambio único y estable. Si has hecho dos cosas distintas, haz dos commits. Evita los "monster commits" que son imposibles de revisar o de revertir de forma segura.
*   **Longitud Controlada:** Mantén el asunto por debajo de los 70 caracteres y las líneas del cuerpo por debajo de los 100 caracteres. Un mensaje bien formateado es mucho más fácil de leer en la terminal y en las herramientas de gestión de Git.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Tipos permitidos:** `feat`, `fix`, `ref`, `perf`, `docs`, `test`, `build`, `ci`, `chore`, `style`, `meta`, `license`.
*   **Formato del footer:** Soporta `Fixes #1234`, `Refs GH-1234`, `Co-Authored-By`.
*   **Enfoque:** Historial semántico, cumplimiento de estándares de ingeniería y trazabilidad de cambios.
