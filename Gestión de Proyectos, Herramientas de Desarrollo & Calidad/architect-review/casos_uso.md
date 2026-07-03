# Casos de Uso: Master Software Architect

Esta skill te proporciona un arquitecto de software de élite especializado en patrones modernos como **Arquitectura Limpia (Clean Architecture)**, sistemas distribuidos, microservicios y diseño orientado al dominio (DDD). Es tu socio para asegurar la integridad arquitectónica, la escalabilidad y la mantenibilidad de sistemas complejos, proporcionando revisiones exhaustivas y guías de diseño robustas.

### 1. Revisión de Arquitectura Limpia y Hexagonal
> *"Revisa mi implementación actual de módulos. ¿Cumplimos con los principios de **Arquitectura Limpia y Arquitectura Hexagonal**? Asegúrate de que las reglas de negocio (entidades y casos de uso) no tengan dependencias directas de la infraestructura (BBDD, APIs externas) y que la inversión de dependencias esté correctamente aplicada."*

### 2. Diseño de Sistemas Distribuidos y Microservicios
> *"Estamos migrando un monolito a microservicios. Ayúdame a definir los **límites de contexto (bounded contexts)** siguiendo DDD, diseña la estrategia de comunicación entre servicios usando patrones de eventos (EDA) y sugiere cómo manejar la consistencia eventual mediante el patrón Saga para transacciones distribuidas."*

### 3. Evaluación de Escalabilidad y Resiliencia
> *"Analiza nuestro diseño para asegurar que pueda escalar horizontalmente para soportar 10x el tráfico actual. Recomienda patrones de resiliencia como **Circuit Breaker, Bulkhead y Retry**, y evalúa nuestra estrategia de caché distribuida con Redis para minimizar la latencia en las consultas más frecuentes."*

### 4. Auditoría de Seguridad Arquitectónica (Zero Trust)
> *"Realiza una revisión de la arquitectura de seguridad de nuestro sistema. Evalúa la implementación del modelo **Zero Trust**, la gestión de tokens JWT con OAuth2/OIDC y cómo estamos manejando los secretos (ej. HashiCorp Vault). Asegúrate de que existan fronteras de seguridad claras y una estrategia de defensa en profundidad."*

### 5. Documentación de Decisiones Arquitectónicas (ADR)
> *"Ayúdame a documentar el cambio que vamos a realizar en la capa de persistencia. Crea un **Registro de Decisión Arquitectónica (ADR)** que detalle el contexto, las alternativas consideradas, la decisión final (ej. PostgreSQL vs. MongoDB), los compromisos (trade-offs) aceptados y el impacto esperado en la mantenibilidad a largo plazo."*

---

### 💡 Secretos del Maestro Arquitecto:
*   **Mantenibilidad sobre Conveniencia:** No elijas la solución más rápida si va a crear una deuda técnica impagable. Una buena arquitectura es aquella que permite realizar cambios en el futuro con un coste mínimo.
*   **Desacoplamiento Real:** El uso de interfaces y la inversión de dependencias no es solo una moda; es lo que permite que tu código de negocio sobreviva a cambios en la base de datos o en los proveedores de cloud.
*   **Diseño para el Fallo:** En sistemas distribuidos, el fallo de un componente no es una posibilidad, es una certeza. Diseña tu arquitectura asumiendo que las cosas van a fallar y asegúrate de que el sistema sea capaz de recuperarse o degradarse graciosamente.
*   **Abstracción Justa:** Evita el "over-engineering". No añadidas capas de abstracción innecesarias si el problema no las requiere. La mejor arquitectura es la más simple que resuelve el problema actual y permite la evolución futura.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Marcos de trabajo:** Clean Architecture, DDD, Microservices, Cloud-Native, Security-first.
*   **Entregables:** Revisiones de diseño, diagramas C4, ADRs, guías de refactorización y planes de validación de arquitectura.
*   **Enfoque:** Integridad del sistema, visión a largo plazo y excelencia técnica.
