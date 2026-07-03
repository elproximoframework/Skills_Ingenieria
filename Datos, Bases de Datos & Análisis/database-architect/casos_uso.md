# Casos de Uso: Database Architect

Esta skill convierte a Antigravity en un arquitecto de bases de datos experto, especializado en el diseño de capas de datos desde cero, selección de tecnologías, modelado de esquemas y arquitecturas escalables.

### 1. Selección de Tecnología de Base de Datos
> *"Estoy construyendo una aplicación de **análisis de datos en tiempo real** para sensores IoT. Ayúdame a elegir entre PostgreSQL con TimescaleDB, InfluxDB o MongoDB, comparando sus ventajas en cuanto a escalabilidad, coste y facilidad de consulta."*

### 2. Diseño de Esquema y Modelado (ERD)
> *"Diseña el esquema de base de datos para una plataforma de **E-commerce multi-inquilino (SaaS)**. Necesito ver las relaciones entre tablas de productos, pedidos, clientes y tiendas. Por favor, genera un diagrama ERD en formato Mermaid."*

### 3. Estrategia de Indexación y Rendimiento
> *"Mi base de datos actual es muy lenta en las búsquedas de usuarios por múltiples criterios. Propón una **estrategia de indexación** basada en nuestros patrones de consulta más frecuentes, incluyendo índices compuestos y parciales si es necesario."*

### 4. Planificación de Migraciones Zero-Downtime
> *"Queremos migrar nuestra base de datos de producción de **MySQL a PostgreSQL**. Diseña una estrategia de migración paso a paso que garantice cero tiempo de inactividad, incluyendo la sincronización de datos y el plan de rollback en caso de error."*

### 5. Arquitectura de Caching y Escalabilidad
> *"Diseña una **arquitectura de caché** de varios niveles (Redis + Caché de aplicación) para reducir la carga en nuestra base de datos principal. Explícame cómo gestionaríamos la invalidación de caché para que los datos siempre estén actualizados."*

---

### 💡 Consejos para la arquitectura de datos:
*   **Requerimientos Primero:** Antes de elegir una base de datos, define tus patrones de acceso: ¿tienes muchas lecturas, muchas escrituras, o necesitas consultas analíticas complejas?
*   **Normalización vs Denormalización:** No normalices en exceso si el rendimiento de lectura es crítico. Un equilibrio saludable (generalmente hasta 3NF) suele ser lo mejor para la mayoría de aplicaciones.
*   **Escalabilidad Horizontal:** Diseña pensando en el futuro. Si esperas millones de registros, considera estrategias de **particionamiento o sharding** desde la fase de diseño inicial.
*   **Simplicidad:** A veces, una base de datos relacional bien configurada es mejor que una arquitectura NoSQL compleja. No añadas complejidad tecnológica si no es estrictamente necesario.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**. Esta es una skill de consultoría arquitectónica.
*   **Tecnologías:** Conocimiento profundo en SQL (Postgres, MySQL, SQL Server), NoSQL (Mongo, Dynamo, Cassandra), Series Temporales, Grafos y motores de búsqueda.
*   **Propósito:** Enfocado en el diseño y la estructura. Para optimización de consultas específicas, puedes combinar esta skill con `database-optimizer`.
