# Casos de Uso: Analyze Project - Root Cause Analyst

Esta skill técnica realiza un análisis forense de las sesiones de codificación asistidas por IA. No se limita a mostrar métricas, sino que analiza el **porqué** de los cambios en el alcance, identifica patrones de retrabajo, detecta "puntos calientes" de fricción en el código y sugiere mejoras concretas para los prompts y la salud general del proyecto.

### 1. Análisis Forense de Sesiones de Codificación
> *"Ejecuta `/analyze-project` sobre el espacio de trabajo actual. Analiza las últimas 10 conversaciones en la carpeta `brain/`, extrae los artefactos de tareas y planes de ejecución, y genera un informe que explique qué cambió desde la petición inicial hasta el trabajo final. Clasifica si los cambios fueron debidos a ambigüedad en la especificación, errores del agente o fragilidad del repositorio."*

### 2. Evaluación de Suficiencia de Prompts
> *"Realiza un análisis de **suficiencia de prompts** de nuestras sesiones recientes. Puntúa mis peticiones iniciales del 0 al 2 en categorías como claridad, límites del alcance (boundedness), criterios de aceptación y especificidad arquitectónica. Dime qué ingredientes faltantes en mis prompts están correlacionados con que la IA tenga que replanificar el trabajo a mitad de camino."*

### 3. Identificación de "Friction Hotspots" en el Código
> *"Basándote en el historial de sesiones, identifica qué **subsistemas o archivos** concentran la mayor cantidad de retrabajo o ciclos de verificación fallidos. Genera un mapa de fricción que muestre si los problemas en esos archivos se deben a una arquitectura brilla, falta de pruebas o complejidad legítima de la tarea."*

### 4. Clasificación de Cambios en el Alcance (Scope Delta)
> *"Analiza el crecimiento del alcance en el proyecto actual. Clasifica las desviaciones en: **Alcance añadido por el humano** (mejoras opcionales), **Alcance descubierto necesario** (dependencias ocultas o correcciones obligatorias) y **Sobre alcance introducido por el agente**. Proporciona evidencia de cada clasificación para entender cómo estamos gestionando el tiempo."*

### 5. Informe de Salud del Proyecto y Recomendaciones
> *"Genera un **informe de salud del proyecto (Project Health Report)** completo. Incluye el porcentaje de éxito al primer intento, la tasa de replanificación y los hallazgos no obvios (ej. 'la mayoría de los abandonos ocurren cuando faltan criterios de validación'). Proporciona recomendaciones específicas y accionables para optimizar nuestras futuras interacciones con la IA."*

---

### 💡 Secretos del Analista Forense de Proyectos:
*   **El Retrabajo es una Señal:** No veas las revisiones de un plan como un fallo, sino como una señal de intensidad de iteración. El objetivo es entender la "forma" del retrabajo: ¿ocurre al principio (bueno, descubrimiento) o al final durante la verificación (malo, churn)?
*   **Diferencia Causa Raíz:** Es vital separar el error del agente de la fricción del repositorio. Si un archivo está tan acoplado que cualquier cambio rompe algo, la causa raíz es la "Fragilidad del Repo", no una mala decisión de la IA.
*   **Hallazgos No Obvios:** Un buen análisis detecta patrones sutiles, como por ejemplo que las sesiones con prompts cortos funcionan bien si el contexto del repo es obvio, pero fallan estrepitosamente en tareas de integración complejas.
*   **Optimización Continua:** Usa esta skill periódicamente para actualizar la guía de mejora de prompts. Aprender de lo que NO funcionó en sesiones pasadas es la forma más rápida de volverse un "power user" de la codificación asistida por IA.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Acceso:** Necesita acceso a la carpeta de historial de conversaciones (`~/.gemini/antigravity/brain/`).
*   **Entregables:** Informe de análisis de sesión en Markdown (`session_analysis_report.md`), tips de mejora de prompts y mapa de fricción de subsistemas.
*   **Comandos clave:** `/analyze-project`, "Root cause my recent sessions", "Update project health state".
