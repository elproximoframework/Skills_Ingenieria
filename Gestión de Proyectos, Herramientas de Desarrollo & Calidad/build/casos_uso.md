# Casos de Uso: Build - Feature Development Pipeline

Esta skill gestiona un pipeline de desarrollo de funcionalidades en 4 fases: **Investigación, Planificación de Implementación, Seguimiento de Progreso y Ejecución de Fases**. Está diseñada para construir funcionalidades importantes de forma metódica, evitando el crecimiento descontrolado del alcance (scope creep) y asegurando que cada paso esté validado y documentado.

### 1. Investigación Profunda de una Idea (Subcomando: research)
> *"Inicia la investigación para la nueva funcionalidad de 'chat-interface' mediante `/build research chat-interface`. Analiza el problema que resuelve, los casos de uso, explora el código actual en busca de patrones similares e investiga las mejores prácticas y APIs necesarias en la web. Genera un documento `RESEARCH.md` con los hallazgos detallados."*

### 2. Creación de un Plan de Implementación por Fases (Subcomando: implementation)
> *"Basándote en la investigación previa, crea el plan de ejecución para 'user-auth' con `/build implementation user-auth`. Divide el trabajo en fases pequeñas e independientes que aporten valor por sí mismas, identifica los archivos que se verán afectados y establece criterios de éxito claros para cada etapa en el archivo `IMPLEMENTATION.md`."*

### 3. Configuración del Seguimiento de Progreso (Subcomando: progress)
> *"Configura el rastreo de progreso para el proyecto 'data-export' mediante `/build progress data-export`. Este comando leerá el plan de implementación y generará un archivo `PROGRESS.md` donde registraremos el estado de cada fase, las decisiones arquitectónicas tomadas, los obstáculos encontrados (blockers) y el registro de cada sesión de trabajo."*

### 4. Ejecución de una Fase de Implementación Específica (Subcomando: phase)
> *"Comienza a trabajar en la **Fase 1** de 'chat-interface' con el comando `/build phase 1 chat-interface`. Realiza la investigación técnica específica de esta fase, implementa las tareas una a una, realiza pruebas continuas para asegurar que todo funciona y actualiza el documento de progreso en tiempo real con las decisiones tomadas y los archivos modificados."*

### 5. Consulta de Estado y Siguientes Pasos (Subcomando: status)
> *"¿En qué punto nos encontramos con la funcionalidad de 'dashboard-v2'? Ejecuta `/build status dashboard-v2` para ver qué documentos se han generado, cuál es la fase actual en curso y recibir una sugerencia del siguiente comando exacto que debemos ejecutar para continuar el desarrollo de forma organizada."*

---

### 💡 Secretos del Pipeline de Desarrollo:
*   **Investiga antes de Actuar:** La base de una buena implementación es una investigación sólida. No escatimes en el paso de `research`: ahorra horas de código mal enfocado.
*   **Fases Pequeñas y Valiosas:** Cada fase de implementación debe ser lo suficientemente pequeña para completarse de una sola vez, pero lo suficientemente valiosa para entregar algo funcional o verificable.
*   **Filosofía "Always Works":** No acumules código roto. Prueba cada cambio a medida que lo haces y asegúrate de que el código funcione antes de pasar a la siguiente tarea de la fase.
*   **Control del Alcance (Scope Management):** Si surgen nuevas ideas durante la implementación, no las añadas a la fase actual. Ancúclalas en la sección de notas o como una fase futura para mantener el enfoque y cumplir los plazos.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Estructura de archivos:** Crea automáticamente la carpeta `docs/{nombre-funcionalidad}/`.
*   **Documentos generados:** `RESEARCH.md`, `IMPLEMENTATION.md`, `PROGRESS.md`.
*   **Comandos clave:** `/build research`, `/build implementation`, `/build progress`, `/build phase [n]`, `/build status`.
*   **Enfoque:** Metodología estructurada, documentación continua y validación de requisitos con el usuario.
