# Casos de Uso: Performance Engineer

Esta skill te proporciona un experto en optimización de aplicaciones modernas, observabilidad y rendimiento de sistemas escalables. Se especializa en diagnosticar cuellos de botella en todo el stack (frontend, backend e infraestructura), diseñar pruebas de carga, establecer estrategias de caché multi-nivel y mejorar la eficiencia de recursos para maximizar el rendimiento y minimizar costes.

### 1. Diagnóstico de Cuellos de Botella y Perfilado (Profiling)
> *"Mi aplicación backend en **Node.js** está consumiendo demasiada CPU bajo carga moderada. Realiza un perfilado profundo (`CPU profiling`) para generar 'flame graphs', identifica los 'hotspots' en el código y propón optimizaciones específicas para reducir la latencia y mejorar el rendimiento de los hilos."*

### 2. Optimización de Core Web Vitals (Frontend)
> *"Nuestro sitio web tiene una puntuación baja en **Google Lighthouse**. Optimiza el LCP (Largest Contentful Paint) y el CLS (Cumulative Layout Shift). Implementa estrategias de carga crítica de CSS, dividisíon de bundles (code splitting) y optimización de imágenes para mejorar radicalmente la experiencia del usuario final."*

### 3. Diseño y Ejecución de Pruebas de Carga (Load Testing)
> *"Prepara una **prueba de carga masiva** para nuestro lanzamiento de la próxima semana. Usa `k6` para simular 10,000 usuarios concurrentes, diseña escenarios de tráfico realistas y analiza el comportamiento de la base de datos y los microservicios bajo estrés para identificar el punto de ruptura del sistema."*

### 4. Implementación de Estrategias de Caché Multi-Nivel
> *"Reduce la carga en mi base de datos principal. Diseña e implementa una **estrategia de caché distribuida con Redis** para los resultados de las consultas más pesadas, configura las cabeceras de caché de HTTP para el navegador y optimiza la distribución de contenido estático mediante un CDN como Cloudflare."*

### 5. Monitoreo de SLIs/SLOs y Presupuestos de Rendimiento
> *"Establece un marco de trabajo de **observabilidad con OpenTelemetry**. Configura un dashboard en Grafana que rastree nuestro SLI de latencia (P95 < 200ms), define presupuestos de rendimiento (performance budgets) integrados en el CI/CD y crea alertas proactivas que nos avisen de regresiones antes de que afecten a los usuarios."*

---

### 💡 Principios del Ingeniero de Rendimiento:
*   **Mide Dos Veces, Corta Una:** Nunca optimices por intuición. Usa datos reales de perfilado y trazas distribuidas para atacar el problema que realmente está causando el retraso. El 80% de la mejora suele venir del 20% del código.
*   **Rendimiento Percibido vs. Real:** A veces, hacer que algo PAREZCA más rápido (ej. barras de progreso, carga optimista) es más valioso para el usuario que reducir unos pocos milisegundos de tiempo de servidor.
*   **Presupuestos de Rendimiento:** La optimización no es un evento de una sola vez. Integra límites de tamaño de bundle y tiempos de respuesta en tu GitOps para que el sistema "se queje" automáticamente si una nueva funcionalidad introduce lentitud.
*   **Saturación y Latencia:** Monitoriza no solo qué tan rápido responden tus servicios, sino qué tan cerca están de su límite de recursos (CPU, Memoria, I/O). Un sistema al 90% de saturación verá su latencia dispararse de forma no lineal.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Especialidades:** Profiling (CPU/Memory), Load Testing (k6/Artillery), Observabilidad (OpenTelemetry), Core Web Vitals, Caché (Redis/CDN).
*   **Enfoque:** Optimización basada en datos, escalabilidad predictiva y eficiencia de costes de infraestructura.
*   **Resultado:** Informe de cuellos de botella, scripts de prueba de carga, configuraciones de caché y dashboards de rendimiento operativos.
