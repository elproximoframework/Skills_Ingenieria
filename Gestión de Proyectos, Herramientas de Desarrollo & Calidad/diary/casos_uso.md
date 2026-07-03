# Casos de Uso: Unified Diary System - Registro Automatizado de Progreso

Esta skill implementa un sistema unificado de diario para desarrolladores que gestionan múltiples proyectos. Permite registrar el progreso diario de forma aislada por proyecto, sincronizar los hitos con un diario global y automatizar la actualización de notas en Notion y Obsidian. Es una herramienta esencial para mantener la trazabilidad, capturar aprendizajes y asegurar que el contexto del proyecto esté siempre fresco para la IA.

### 1. Registro Diario de Hitos y Cambios (Local)
> *"He terminado la sesión de hoy en el proyecto 'web-dashboard'. Utiliza la skill de **diary** para generar el registro de progreso local. Identifica el nombre del proyecto automáticamente, resume los commits realizados, los archivos modificados y las soluciones técnicas implementadas. Guarda el archivo en `diary/2024/05/2024-05-20-web-dashboard.md`."*

### 2. Sincronización con Diario Global y Cloud (Notion/Obsidian)
> *"Tras guardar el log local, activa el proceso de **Fusión Inteligente**. Extrae el progreso de hoy y fusiónalo en el diario global sin sobrescribir la información de otros proyectos. Una vez fusionado, ejecuta el script de sincronización para que mis notas en Notion y Obsidian se actualicen automáticamente con el estado actual del desarrollo."*

### 3. Extracción de Aprendizajes y Mejora de Reglas
> *"Revisa los logs de la última semana y utiliza la función de **Experience Extraction**. Identifica nuevas reglas de codificación que hayamos descubierto, optimizaciones en los flujos de trabajo o soluciones a problemas recurrentes. Presenta estos puntos para que los apruebe e intégrelos en nuestra base de conocimientos (Knowledge Base) automáticamente."*

### 4. Refresco Automático del Contexto del Agente
> *"Antes de cerrar la tarea, ejecuta el paso de **Refresh Project Context**. Escanea el estado actual del repositorio y actualiza el archivo `AGENT_CONTEXT.md`. Esto asegurará que, en nuestra próxima sesión, la IA tenga una visión clara y actualizada de en qué punto nos quedamos y cuáles son los siguientes pasos pendientes."*

---

### 💡 Secretos del Sistema de Diario Unificado:
*   **Atomicidad y Flujo Continuo:** Las fases del sistema (identificación, escritura, extracción, fusión y sincronización) son un flujo atómico. La IA realizará todos los pasos de una sola vez sin interrupciones para asegurar que la información no se pierda ni se fragmente.
*   **Cortafuegos de Contexto:** El diario local de un proyecto nunca se contamina con datos de otros proyectos. Esto es vital para que, al retomar un trabajo meses después, el contexto sea puro y específico de ese repositorio.
*   **Aprendizaje del Error:** La sección de `Troubleshooting` no es solo informativa. Al registrar por qué falló algo y cómo se arregló, estás construyendo una base de datos de soluciones que la IA consultará en el futuro para evitar cometer el mismo error dos veces.
*   **Notion/Obsidian como Centro de Comando:** Al sincronizar con herramientas externas, puedes revisar el progreso de todos tus proyectos desde cualquier dispositivo, manteniendo una visión clara de tus "Next Steps" y compromisos de entrega.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Integraciones:** Notion (vía API), Obsidian (archivos locales), y scripts de Python personalizados para gestión de archivos.
*   **Estratigrafía:** Carpeta `diary/` local por proyecto y carpeta global unificada.
*   **Enfoque:** Trazabilidad extrema, preservación de contexto y mejora continua basada en datos.
