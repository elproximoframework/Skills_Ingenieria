# Casos de Uso: Debugging Strategies - Técnicas de Resolución Sistemática

Esta skill transforma la depuración de una adivinanza frustrante en una resolución sistemática de problemas mediante estrategias probadas, herramientas de perfilado y un análisis metódico de la causa raíz. Es ideal para rastrear errores elusivos, investigar problemas de rendimiento o gestionar incidentes en producción en cualquier pila tecnológica.

### 1. Rastreo Sistemático de Errores Elusivos
> *"Estamos experimentando un error intermitente que solo ocurre los viernes por la tarde. Utiliza **debugging-strategies** para capturar logs, trazas y detalles del entorno en esos momentos. Aplica una técnica de búsqueda binaria para estrechar el cerco sobre el código sospechoso e instrumenta el sistema con telemetría específica para cazar el bug 'en vivo'."*

### 2. Investigación de Cuellos de Botella de Rendimiento
> *"La latencia de la API ha subido un 200%. Utiliza herramientas de **perfilado (profiling)** para inspeccionar el uso de CPU y memoria. Diseña experimentos controlados (como variar el tamaño del pool de conexiones o añadir caché) para validar hipótesis sobre el origen del problema y documenta qué cambios producen las mejores optimizaciones."*

### 3. Gestión y Análisis de Incidentes en Producción
> *"Tenemos un incidente activo en producción: el sistema está devolviendo errores 500 masivamente. Analiza los **crash dumps y stack traces** más recientes, correlaciónalos con los últimos cambios desplegados y utiliza un enfoque de aislamiento para identificar el módulo que está fallando, proporcionando un diagnóstico rápido para la restauración del servicio."*

### 4. Depuración de Sistemas Distribuidos Complejos
> *"El flujo de datos entre microservicios se corta aleatoriamente. Utiliza **trazado distributivo (distributed tracing)** para seguir el camino de las peticiones a través de múltiples servicios. Identifica puntos de fallo silenciosos, problemas de latencia de red o fallos en el manejo de reintentos (retries) que estén afectando a la consistencia del sistema global."*

### 5. Documentación de Hallazgos y Verificación de Soluciones
> *"Una vez resuelto el problema de la base de datos, **documenta todo el proceso**: desde la reproducción inicial hasta el experimento final que confirmó la fix. Asegúrate de verificar que la solución no solo arregla el incidente actual, sino que no introduce regresiones de rendimiento en otros componentes críticos."*

---

### 💡 Secretos del Estratega de Depuración:
*   **La Curiosidad Metódica:** No te conformes con que el error desaparezca. Entiende exactamente qué lo causó y cómo lo arreglaste. La curiosidad es el motor, pero el método es lo que garantiza que el error no vuelva.
*   **Instrumentación Inteligente:** No inundes el código con miles de logs. Añade logs específicos y estratégicos que respondan a preguntas clave: "¿Los datos llegaron aquí?", "¿Qué forma tenían?", "¿Cuánto tiempo tardó este proceso?".
*   **Aísla las Variables:** Cuando pruebes una solución, cambia solo una cosa a la vez. Si cambias tres cosas y el error desaparece, no sabrás cuál fue la causa real y estarás volando a ciegas en el futuro.
*   **Aprende de la Historia:** Utiliza el historial de Git (`git bisect`) para encontrar exactamente en qué commit se introdujo un error. A menudo, el contexto del cambio original te dará la pista definitiva sobre por qué algo se rompió.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Acciones incluidas:** Reproducción, captura de logs, diseño de experimentos, búsqueda binaria, instrumentación de código y validación formal de fixes.
*   **Uso ideal:** Bugs complejos, problemas de rendimiento, sistemas distribuidos e incidentes críticos en producción.
*   **Enfoque:** Resolución científica de problemas, eficiencia y rigor técnico.
