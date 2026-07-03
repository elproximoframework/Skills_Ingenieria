# Casos de Uso: SPDD - Workflow de Desarrollo Sistemático

Esta skill (SPDD - Simple Product Development Document) implementa un flujo de trabajo estructurado en tres fases: **Investigación, Especificación e Implementación**. Está diseñado para transformar dudas o requisitos vagos en código sólido y bien documentado, actuando como un cartógrafo técnico que primero mapea el sistema existente antes de proponer cambios o nuevas funcionalidades.

### 1. Fase de Investigación: Cartografía Técnica
> *"Activa el rol de **Codebase Research Agent** de SPDD. Analiza la funcionalidad de 'webhooks' tal como existe hoy. No sugieras mejoras ni refactorizaciones; simplemente describe qué archivos están involucrados, dónde se encuentran y cómo interactúan los componentes. Genera el mapa del sistema actual en `docs/prds/prd_current_task.md` y prepárate para la fase de especificación."*

### 2. Fase de Especificación: Diseño y Planificación
> *"Una vez concluida la investigación, utiliza la fase **2-spec** de SPDD para planificar la tarea. Define los objetivos, los criterios de aceptación y desglosa la implementación en pasos atómicos. Asegúrate de respetar los patrones de diseño identificados durante la fase de investigación y de documentar cualquier deuda técnica que deba ser considerada."*

### 3. Fase de Implementación: Ejecución Rigurosa
> *"Carga la fase **3-implementation** de SPDD para ejecutar los cambios planeados. Sigue paso a paso la especificación técnica, realiza pruebas continuas para asegurar que cada pequeño cambio funcione y actualiza el estado del proyecto. Al finalizar, verifica que la implementación cumple con todos los criterios de aceptación definidos en la fase de spec."*

### 4. Análisis de Proyectos Existentes vs. Nuevos
> *"Utiliza SPDD para iniciar un **proyecto nuevo**. Investiga y lista la mejor estructura de carpetas y bibliotecas estándar del mercado para una stack de Next.js + Tailwind. Si el **proyecto ya existe**, identifica los patrones actuales que deben ser respetados para que el nuevo código se integre de forma natural y cohesiva con el sistema base."*

---

### 💡 Secretos del Workflow SPDD:
*   **Investigación Pura:** La fase 1 es sagrada. No intentes arreglar nada mientras investigas. Un buen "mapa" del sistema actual es la única forma de garantizar que la especificación posterior sea precisa y no cause efectos secundarios inesperados.
*   **Cero Asunciones:** No asumas cómo funciona el código; léelo integralmente. El SPDD exige una descomposición clara de la duda del usuario en áreas de investigación específicas (Bases de datos, UI, Rutas, etc.).
*   **Transiciones Claras:** El flujo está diseñado para ser secuencial. Termina siempre con una acción clara para pasar a la siguiente fase (ej. `/clear` y cargar la siguiente guía). Esto mantiene el contexto del agente limpio y enfocado en la tarea actual.
*   **Documentación Evolutiva:** Los documentos generados en cada fase (`prd_current_task.md`, planes de acción) no son burocracia, sino la base de conocimiento que permite a la IA y a otros desarrolladores entender el hilo conductor del desarrollo.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Fases:** 1-Research (Investidación), 2-Spec (Especificación), 3-Implementation (Implementación).
*   **Salida obligatoria:** Generación de archivos en `docs/prds/` con YAML frontmatter.
*   **Enfoque:** Metódico, descriptivo y orientado a la ejecución paso a paso sin "scope creep".
