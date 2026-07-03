# Casos de Uso: Google Analytics Automation

Esta skill permite automatizar todas las tareas de Google Analytics 4 (GA4) a través de Rube MCP (Composio). Puedes generar informes estándar, por lotes, de embudo (funnels) y tablas dinámicas (pivots), así como gestionar cuentas, propiedades y eventos clave directamente mediante comandos, sin necesidad de navegar por la interfaz de Google.

### 1. Generación de Informes de Tráfico y Conversión
> *"Obtén un informe de los últimos 30 días para mi propiedad de GA4. Necesito ver las **sesiones, usuarios activos y tasa de rebote** desglosados por 'sesionSource' y 'sessionMedium'. Ordena los resultados por número de sesiones de forma descendente y devuélveme los primeros 20 resultados."*

### 2. Análisis de Embudos de Conversión (Funnels)
> *"Analiza el proceso de compra en mi web. Crea un **informe de embudo** con tres pasos: 1. `session_start`, 2. `view_item` y 3. `purchase`. Dime cuántos usuarios pasan de un paso a otro y cuál es la tasa de abandono en cada etapa para identificar dónde estamos perdiendo más clientes potenciales."*

### 3. Informes Comparativos por Lotes (Batch Reports)
> *"Para mi informe mensual, necesito tres tablas diferentes: una con el **rendimiento por dispositivo** (mobile vs desktop), otra con las **páginas más vistas** (`pagePath`) y una tercera con los **eventos clave** realizados. Ejecuta estas tres consultas en una sola llamada de `BATCH_RUN_REPORTS` y preséntame un resumen consolidado."*

### 4. Tablas Dinámicas (Pivots) para Análisis Cruzado
> *"Cruza los datos de nuestros usuarios. Genera un **informe de tabla dinámica (pivot)** que muestre en las filas el 'país' del usuario y en las columnas la 'categoría de dispositivo'. La métrica principal debe ser el 'totalRevenue' para entender qué combinaciones de ubicación y dispositivo generan más ingresos."*

### 5. Auditoría de Propiedades y Eventos Clave
> *"Lista todas las **propiedades disponibles** en mi cuenta de Google Analytics. Para la propiedad principal, obtén la lista de todos los 'eventos clave' (anteriormente conversiones) configurados y verifica si el evento `form_submit` está marcado correctamente como una conversión."*

---

### 💡 Secretos de la Automatización con Google Analytics:
*   **Conexión Rube MCP:** Esta skill utiliza Composio. Asegúrate de que la conexión a `google_analytics` esté activa ejecutando `RUBE_MANAGE_CONNECTIONS`. No necesitas configurar APIs manualmente, solo seguir el enlace de OAuth.
*   **IDs Correctos:** GA4 usa IDs de recurso completos. Asegúrate de usar siempre el formato `properties/123456789`. Usar solo el número ID sin el prefijo causará errores.
*   **Compatibilidad de Dimensiones:** No todas las dimensiones y métricas se pueden mezclar. Antes de informes complejos, usa `GOOGLE_ANALYTICS_CHECK_COMPATIBILITY` para ahorrar tiempo y evitar errores de consulta.
*   **Fechas Relativas:** Puedes usar términos como `today`, `yesterday` o `30daysAgo` en tus consultas. Es ideal para automatizar informes semanales o diarios sin tener que calcular las fechas exactas manualmente.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito** (requiere cuenta en GA4).
*   **Integración:** Rube MCP (Composio toolkit `google_analytics`).
*   **Capacidades:** Informes estándar, batch, pivots, funnels, gestión de cuentas y metadatos.
*   **Automatización:** Ideal para integrarse con Slack para recibir informes diarios automáticos o con hojas de cálculo para poblar dashboards periódicos.
