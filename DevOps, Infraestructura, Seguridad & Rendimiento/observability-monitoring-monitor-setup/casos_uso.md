# Casos de Uso: Monitoring & Observability Setup

Esta skill te proporciona un experto en la implementación de soluciones de monitoreo y observabilidad desde cero. Se especializa en configurar la recolección de métricas, el rastreo distribuido, la agregación de logs y la creación de dashboards accionables que proporcionan una visibilidad completa de la salud y el rendimiento del sistema.

### 1. Evaluación y Diseño de Arquitectura de Monitoreo
> *"Actualmente no tenemos visibilidad sobre lo que pasa en nuestros servidores. Realiza una **evaluación de nuestra infraestructura** y diseña un stack de monitoreo completo que incluya métricas para el servidor, la base de datos y la capa de aplicación. Proporciona un diseño que sea escalable conforme crezca el tráfico."*

### 2. Implementación de los Tres Pilares de la Observabilidad
> *"Ayúdame a implementar los tres pilares de la observabilidad en mi aplicación. Configura la **recolección de métricas** (Prometheus), la **agregación de logs** (Loki) y el **rastreo distribuido** (Jaeger). Proporciona una guía paso a paso para instrumentar mis servicios y asegurar que los datos fluyan correctamente hacia el sistema central."*

### 3. Creación de Dashboards Accionables en Grafana
> *"Necesito ver el estado de salud de mi sistema en tiempo real. Crea **plantillas de dashboards en Grafana** que muestren el uso de recursos, las tasas de error de las APIs y la latencia P95. Los dashboards deben ser claros, fáciles de interpretar y permitir hacer 'drill-down' hacia los logs cuando se detecte una anomalía."*

### 4. Definición de SLOs y Presupuestos de Error
> *"Establece **Objetivos de Nivel de Servicio (SLOs)** para nuestra plataforma de pagos. Define las métricas críticas, calcula los presupuestos de error permitidos y crea un dashboard de seguimiento que nos avise proactivamente antes de que agotemos nuestro margen de error permitido mensualmente."*

### 5. Desarrollo de Runbooks de Alertas
> *"Hemos configurado alertas, pero el equipo no sabe siempre qué hacer cuando se activan. Crea **Runbooks detallados para cada alerta crítica**. Documenta los procedimientos de respuesta, los comandos de diagnóstico necesarios y las rutas de escalada para minimizar el tiempo medio de resolución (MTTR)."*

---

### 💡 Estrategias para una Observabilidad Efectiva:
*   **Acción sobre Datos:** Un dashboard bonito no sirve de nada si no lleva a una acción. Diseña tus visualizaciones para que resalten inmediatamente las desviaciones de la normalidad y proporcionen contexto suficiente para empezar a investigar.
*   **Instrumentación desde el Inicio:** No dejes el monitoreo para el final. Integra la generación de métricas y trazos como parte del desarrollo de cada nueva funcionalidad. Esto facilita enormemente la depuración en entornos de desarrollo y staging.
*   **Reduce el Ruido de Alertas:** Demasiadas alertas provocan fatiga y hacen que se ignoren los problemas reales. Ajusta los umbrales de alerta basándote en datos históricos y asegúrate de que cada alerta sea "accionable" y necesaria.
*   **Visibilidad de Extremo a Extremo:** Asegúrate de que tu monitoreo cubra desde el frontend (experiencia de usuario real) hasta la infraestructura de base de datos, permitiendo correlacionar un error del usuario con un fallo específico en el backend.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Componentes:** Recolección de métricas, agregación de logs, rastreo distribuido, dashboards, estrategias de alerta.
*   **Salida:** Diseño de arquitectura, plan de implementación, catálogo de métricas, plantillas de dashboards y runbooks de respuesta.
*   **Objetivo:** Reducir el MTTR, habilitar la detección proactiva de problemas y proporcionar visibilidad total del sistema.
