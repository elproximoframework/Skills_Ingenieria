# Casos de Uso: Backend Architect

Esta skill convierte a Antigravity en un arquitecto de sistemas backend experto, especializado en el diseño de APIs escalables, arquitecturas de microservicios y sistemas distribuidos resilientes.

### 1. Diseño de Arquitectura de Microservicios
> *"Estamos dividiendo nuestro monolito en microservicios. Ayúdame a **definir los límites de los servicios (Bounded Contexts)** siguiendo los principios de DDD (Domain-Driven Design) y diseña el patrón de comunicación entre ellos (REST vs gRPC)."*

### 2. Implementación de Arquitecturas Event-Driven
> *"Diseña un sistema de procesamiento de pedidos utilizando una **arquitectura basada en eventos con Kafka**. Necesito ver cómo se comunican los servicios de 'Inventario', 'Pagos' y 'Envío' de forma asíncrona y cómo manejamos la consistencia eventual."*

### 3. Estrategias de Resiliencia y Tolerancia a Fallos
> *"Nuestra API suele fallar cuando el servicio de mapas externo está lento. Ayúdame a implementar el patrón **Circuit Breaker (Interruptor)** y políticas de reintentos con 'exponential backoff' para que el sistema no se bloquee por completo."*

### 4. Diseño de Capa de Observabilidad
> *"Diseña una estrategia completa de **observabilidad** para nuestro clúster de backend. Incluye el rastreo distribuido (Distributed Tracing) con OpenTelemetry, el registro estructurado de logs con IDs de correlación y los dashboards de métricas críticas (RED patterns)."*

### 5. Arquitectura de API Gateway y BFF
> *"Necesito configurar un **API Gateway (ej. Kong o AWS Gateway)** que gestione la autenticación centralizada, el límite de tasa (Rate Limiting) y la transformación de peticiones. Además, diseña un patrón **BFF (Backend-for-Frontend)** específico para nuestra aplicación móvil."*

---

### 💡 Consejos para la arquitectura backend:
*   **Contratos Primero:** Diseña siempre tus APIs (REST, GraphQL o gRPC) antes de escribir el código. Los contratos claros facilitan el trabajo paralelo de frontend y otros microservicios.
*   **Sin Estado (Stateless):** Mantén tus servicios backend sin estado siempre que sea posible. Esto permite escalar horizontalmente de forma infinita simplemente añadiendo más instancias tras un balanceador de carga.
*   **Límites Claros:** Un microservicio no debe conocer los detalles internos de otro. Usa APIs y eventos bien definidos para la comunicación y evita compartir bases de datos entre servicios.
*   **Diseña para el Fallo:** En un sistema distribuido, las cosas fallarán. Implementa siempre timeouts, circuit breakers y respuestas de fallback (degradación elegante) desde el primer día.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**. Esta es una skill de consultoría arquitectónica de alto nivel.
*   **Flujo de Trabajo:** Esta skill se utiliza después de que `database-architect` haya definido la capa de datos.
*   **Documentación Genereada:** Capaz de crear diagramas de arquitectura en Mermaid, especificaciones OpenAPI y registros de decisiones arquitectónicas (ADRs).
