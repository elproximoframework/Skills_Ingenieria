# Casos de Uso: Backend Feature Development (Orquestador)

Esta skill actúa como un director de orquesta para el desarrollo completo de funcionalidades (features) de principio a fin. Coordina a múltiples sub-agentes especializados en análisis de negocio, arquitectura, implementación, seguridad, QA y despliegue para asegurar una entrega coherente y profesional.

### 1. Desarrollo Integral de Funcionalidades (End-to-End)
> *"Necesito implementar una funcionalidad de **'Suscripciones Premium'**. Orquesta todo el proceso, desde el análisis de requisitos y el diseño de la arquitectura hasta la implementación del backend, la integración con la pasarela de pagos y el plan de despliegue con flags."*

### 2. Coordinación de Equipos y Microservicios
> *"Vamos a añadir un **sistema de notificaciones en tiempo real** que afecta a tres microservicios diferentes. Usa esta skill para alinear los contratos de las APIs, planificar las migraciones de datos necesarias y asegurar que el frontend esté sincronizado con los nuevos eventos."*

### 3. Implementación de Metodologías Ágiles (TDD/BDD)
> *"Quiero desarrollar la funcionalidad de **'Carrito de Compra'** siguiendo **TDD (Test-Driven Development)**. Planifica las fases para que primero se definen los tests de aceptación, luego se implementen las APIs y finalmente se valide la seguridad y el rendimiento."*

### 4. Estrategia de Despliegue con Feature Flags
> *"Prepara el lanzamiento de la nueva **página de búsquedas avanzadas**. Configura una estrategia de despliegue tipo **Canary** (empieza con el 5% del tráfico) y asegúrate de que tengamos un 'kill switch' (feature flag) por si detectamos errores de rendimiento en producción."*

### 5. Auditoría y Documentación de Ciclo Completo
> *"Genera toda la documentación técnica para la funcionalidad de **'Exportación de Datos'**. Necesito los diagramas de arquitectura, la especificación OpenAPI, la guía de despliegue y los resultados de las pruebas de carga y escaneos de seguridad."*

---

### 💡 Cómo funciona este orquestador:
*   **Fases Definidas:** El proceso se divide en 4 fases críticas: Descubrimiento, Implementación, Calidad (QA) y Despliegue/Monitoreo.
*   **Agentes Especialistas:** Esta skill no hace todo el trabajo sola; invoca a "agentes expertos" (como el arquitecto de seguridad o el ingeniero de performance) para cada tarea específica.
*   **Seguridad Primero:** No se realiza ningún cambio en producción sin un plan de rollback (marcha atrás) validado y pruebas de seguridad OWASP completadas.
*   **Observabilidad Nativa:** Cada funcionalidad nueva nace con tableros de monitoreo, métricas de negocio (KPIs) y rastreo de errores configurados desde el primer día.

---

### ⚙️ Requisitos y Parámetros
*   **Suscripción:** **Totalmente gratuito**. Orquesta el uso de otras skills.
*   **Parámetros Obligatorios:**
    *   `--feature`: Nombre y descripción de la funcionalidad.
    *   `--methodology`: Enfoque de desarrollo (traditional, tdd, bdd, ddd).
    *   `--complexity`: Nivel de complejidad (simple, medium, complex, epic).
*   **Estrategias de Despliegue:** Soporta direct, canary, feature-flag, blue-green y a/b-test.
*   **Criterio de Éxito:** Cobertura de tests > 80%, sin vulnerabilidades críticas y cumplimiento del presupuesto de rendimiento (SLOs).
