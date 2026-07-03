# Casos de Uso: Incident Runbook Templates - Guías de Respuesta ante Incidentes

Esta skill proporciona plantillas y procedimientos estructurados para la respuesta ante incidentes en producción. Cubre desde la detección y el triaje inicial hasta la mitigación, recuperación y comunicación. Su objetivo es transformar el caos de una caída del sistema en una ejecución metódica y calmada, proporcionando pasos claros para el "cerebro de las 3 AM".

### 1. Creación de Runbooks Específicos por Servicio
> *"Utiliza la skill de **incident-runbook-templates** para crear un manual de procedimientos para nuestro 'Servicio de Pagos'. Define los niveles de severidad (SEV1 a SEV4), los canales de comunicación en Slack, los dashboards de Grafana relevantes y los pasos iniciales de triaje para los primeros 5 minutos tras una alerta."*

### 2. Respuesta y Mitigación ante Caídas del Servicio
> *"Estamos sufriendo una caída total del servicio de autenticación. Carga la plantilla de **Service Outage** y guíame en los pasos de mitigación: verifica el estado de los pods en Kubernetes, revisa los logs en busca de errores críticos, comprueba el historial de despliegues recientes y ejecuta un rollback inmediato si sospechamos de la última versión."*

### 3. Gestión de Incidentes de Base de Datos
> *"La base de datos está experimentando una latencia extrema. Utiliza el **Database Incident Runbook** para identificar conexiones de larga duración, terminar procesos inactivos que bloquean tablas y verificar el lag de replicación. Proporciona los comandos SQL exactos para diagnosticar y solucionar el agotamiento del pool de conexiones."*

### 4. Comunicación Interna y Externa durante Incidentes
> *"Genera una **notificación de incidente** interna para Slack. Utiliza la plantilla de 'Initial Notification' para informar sobre la degradación del servicio de pagos (SEV2), el impacto estimado del 20%, quién es el encargado del incidente y las acciones que se están tomando actualmente."*

### 5. Verificación de Recuperación y Post-Mortem
> *"Una vez mitigado el problema, ejecuta los **pasos de verificación** para asegurar que el sistema es estable: comprueba que la tasa de errores ha vuelto a la normalidad, realiza una prueba de humo de los flujos críticos y programa una sesión de post-mortem para documentar la causa raíz y las acciones preventivas."*

---

### 💡 Secretos de una Respuesta Eficaz:
*   **Escribe para el "Cerebro de las 3 AM":** Durante un incidente, el estrés nubla el juicio. Los runbooks deben ser extremadamente claros, con comandos listos para copiar y pegar, evitando asunciones sobre el conocimiento del ingeniero de guardia.
*   **Siempre ten una Puerta de Salida (Rollback):** El paso más importante ante un despliegue fallido es saber cómo volver atrás de forma segura. Asegúrate de que cada procedimiento de mitigación incluya los pasos de rollback correspondientes.
*   **La Comunicación es Clave:** Mantener a los interesados informados reduce la presión sobre el equipo técnico. Utiliza plantillas de estado periódicas (cada 15-30 min) para dar visibilidad sobre el progreso de la resolución.
*   **Aprende de Cada Caída:** No cierres un incidente sin programar un post-mortem. Analizar qué falló, por qué el runbook no funcionó o cómo se pudo detectar antes es lo que hace que el sistema sea cada vez más resiliente.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Estructura del Runbook:** Impacto, Detección, Triaje, Mitigación, Causa Raíz, Resolución, Verificación y Escalada.
*   **Métricas de Severidad:** Clasificación de incidentes de SEV1 (crítico) a SEV4 (mínimo).
*   **Enfoque:** Estabilidad operativa, reducción del MTTR (Mean Time To Recovery) y profesionalismo en la gestión de crisis.
