# Casos de Uso: Application Performance & Optimization

Esta skill está diseñada para optimizar el rendimiento de aplicaciones de extremo a extremo (E2E). Utiliza agentes especializados en ingeniería de rendimiento, observabilidad y optimización de bases de datos para identificar cuellos de botella mediante perfilado (profiling) avanzado y ejecutar mejoras coordinadas en todo el stack.

### 1. Perfilado Completo y Establecimiento de Baselines
> *"Mi aplicación se siente lenta pero no sé exactamente dónde está el problema. Realiza un **perfilado completo del rendimiento**. Genera 'flame graphs' del uso de CPU, analiza volcados de memoria (heap dumps), rastrea las operaciones de E/S e identifica las rutas críticas que están retrasando la respuesta al usuario."*

### 2. Optimización de Base de Datos y Backend
> *"Basándote en los datos de perfilado, **optimiza la base de datos** y los servicios backend. Analiza los logs de consultas lentas, crea los índices faltantes, optimiza los planes de ejecución e implementa una estrategia de caché con Redis para los resultados de las consultas más frecuentes."*

### 3. Mejora de Core Web Vitals (Frontend)
> *"Optimiza el rendimiento del frontend centrándote en las métricas de **Core Web Vitals**. Implementa 'code splitting', 'tree shaking' y carga diferida (lazy loading). Asegúrate de eliminar los recursos que bloquean la renderización para mejorar el LCP (Largest Contentful Paint) y el tiempo de interactividad."*

### 4. Pruebas de Carga y Validación de Escalamiento
> *"Realiza una **prueba de carga exhaustiva** utilizando herramientas como k6 o Artillery. Diseña escenarios realistas que simulen el tráfico de producción en picos máximos y evalúa cómo responde el sistema ante el estrés. Identifica los puntos de ruptura y propón un plan de capacidad (capacity planning)."*

### 5. Configuración de Observabilidad y Monitoreo de Producción
> *"Configura un **stack de observabilidad** completo. Implementa rastreo distribuido con OpenTelemetry, crea dashboards en Grafana para visualizar las métricas clave y configura alertas en PagerDuty para degradaciones de rendimiento. Define SLIs/SLOs para los servicios críticos."*

---

### 💡 Secretos del Ingeniero de Rendimiento:
*   **No Optimices a Ciegas:** Establece siempre un "baseline" (punto de referencia) antes de hacer cambios. Sin una métrica inicial, es imposible saber si tus optimizaciones realmente funcionaron.
*   **Enfoque en el Usuario:** No todos los milisegundos son iguales. Prioriza las optimizaciones que afectan directamente a la percepción del usuario, como el tiempo de carga de la primera pintura con contenido (FCP).
*   **Presupuestos de Rendimiento (Performance Budgets):** Define límites estrictos para métricas como el tamaño del bundle de JavaScript o el tiempo de respuesta de las APIs. Integra estos presupuestos en tu pipeline de CI/CD para evitar regresiones.
*   **La Regla del 1%:** En sistemas de alta escala, una mejora del 1% en la eficiencia del código o de las consultas puede traducirse en miles de dólares ahorrados en costes de infraestructura y una mejor retención de usuarios.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Metodología:** Fase 1: Perfilado → Fase 2: Backend/DB → Fase 3: Frontend/CDN → Fase 4: Pruebas de Carga → Fase 5: Monitoreo.
*   **Métricas objetivo:** P95 response time < 1s, LCP < 2.5s, TTI < 3.8s, CPU < 70%.
*   **Herramientas compatibles:** DataDog, Prometheus, OpenTelemetry, Grafana, k6, Lighthouse CI.
