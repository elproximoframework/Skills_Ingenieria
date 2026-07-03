# Casos de Uso: Observability Engineer

Esta skill te proporciona un experto en ingeniería de observabilidad para construir sistemas de monitoreo, registro (logging) y rastreo (tracing) de grado de producción. Implementa estrategias integrales de confiabilidad, gestión de SLIs/SLOs y flujos de trabajo de respuesta a incidentes para aplicaciones a escala empresarial.

### 1. Diseño de Arquitectura de Monitoreo y Métricas
> *"Diseña una estrategia de monitoreo integral para mi arquitectura de microservicios con más de 50 servicios. Configura el ecosistema de **Prometheus** con consultas PromQL avanzadas, diseña dashboards en **Grafana** estructurados por servicio y establece una retención de datos eficiente para optimizar costes."*

### 2. Implementación de Rastreo Distribuido (Distributed Tracing)
> *"Mi plataforma de e-commerce tiene problemas de latencia difíciles de rastrear. Implementa rastreo distribuido utilizando **OpenTelemetry y Jaeger**. Asegúrate de mapear las dependencias entre servicios, identificar los cuellos de botella en las transacciones que manejan más de 1M de peticiones diarias y correlacionar los trazos con los logs y métricas."*

### 3. Gestión de Logs a Gran Escala (ELK/Loki)
> *"Configura un sistema de gestión de logs rentable para una aplicación que genera más de 10TB de logs diarios. Implementa el **Stack ELK (Elasticsearch, Logstash, Kibana)** o **Loki** para agregación de logs nativa en la nube, define políticas de enriquecimiento y parseo de logs estructurados, y establece estrategias de almacenamiento por niveles (hot/warm/cold)."*

### 4. Definición de SLIs/SLOs y Presupuestos de Error
> *"Crea un marco de trabajo de **SLIs/SLOs** para mis servicios de API con un objetivo de disponibilidad del 99.9%. Define los indicadores de nivel de servicio (latencia, tasa de errores, saturación), realiza el seguimiento del 'error budget' (presupuesto de errores) y configura alertas inteligentes basadas en la velocidad de consumo del presupuesto (burn rate)."*

### 5. Automatización de Respuesta a Incidentes (PagerDuty/Slack)
> *"Configura un sistema de alertas en tiempo real con **PagerDuty e integración en Slack**. Implementa estrategias de reducción de ruido (clúster de alertas), define flujos de escalada basados en la severidad del incidente y asocia 'runbooks' automatizados a cada alerta crítica para que el equipo de guardia sepa exactamente qué hacer."*

---

### 💡 Secretos del Ingeniero de Observabilidad:
*   **Accionabilidad ante todo:** Una alerta que no requiere una acción inmediata es "ruido". Configura tus sistemas para que solo despierten a alguien si hay un impacto real en el usuario o si el presupuesto de error está en riesgo inminente.
*   **Correlación es la Clave:** No mires métricas, logs o trazos de forma aislada. La verdadera potencia de la observabilidad reside en poder saltar de un log de error a su trazo de ejecución y ver las métricas del sistema en ese momento exacto.
*   **Observabilidad como Código (OaC):** Nunca crees dashboards o alertas manualmente en la interfaz. Usa herramientas como Terraform o Pulumi para que tu infraestructura de monitoreo sea reproducible, versionable y fácil de auditar.
*   **Cultura del Postmortem:** Los incidentes son oportunidades de aprendizaje. Usa tus datos de observabilidad para realizar análisis de causa raíz profundos y crear "blameless postmortems" que mejoren la confiabilidad del sistema a largo plazo.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Stack Tecnológico:** Prometheus, Grafana, ELK, OpenTelemetry, Jaeger, Loki, DataDog, New Relic, CloudWatch.
*   **Enfoque:** Fiabilidad de producción, observabilidad moderna, SRE (Site Reliability Engineering) y escalabilidad.
*   **Resultado:** Dashboards operativos, reglas de alerta afinadas, SLOs documentados y procesos de respuesta a incidentes automatizados.
