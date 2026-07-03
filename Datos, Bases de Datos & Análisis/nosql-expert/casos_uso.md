# Casos de Uso: NoSQL Expert

Esta skill proporciona modelos mentales profesionales y patrones de diseño específicos para bases de datos NoSQL distribuidas de gran escala, como Apache Cassandra, ScyllaDB y Amazon DynamoDB. Se centra en el modelado basado en consultas (Query-First Design).

### 1. Diseño de Arquitecturas para Escala Masiva
> *"Estamos migrando de una base de datos relacional a **DynamoDB** porque hemos crecido demasiado. Ayúdame a identificar nuestros patrones de acceso principales y a diseñar una estrategia de **tabla única (Single-Table Design)** para minimizar las llamadas de red."*

### 2. Evitar Particiones Calientes (Hot Partitions)
> *"Nuestra base de datos Cassandra está experimentando una latencia muy alta en ciertos nodos. Analiza nuestra **clave de partición (Partition Key)** actual y sugiérenos una clave con mayor cardinalidad para distribuir los datos de forma uniforme por todo el clúster."*

### 3. Implementación de Consultas por Rango (Range Queries)
> *"Necesito poder consultar los últimos 30 días de logs de un dispositivo específico de forma eficiente. ¿Cómo debería configurar mis **Clustering Keys / Sort Keys** en Cassandra para que los datos estén pre-ordenados en disco y la lectura sea instantánea?"*

### 4. Denormalización para Rendimiento
> *"En nuestro sistema de redes sociales, necesitamos buscar usuarios por ID pero también por Email. Explícame cómo aplicar el patrón de **duplicación de datos** en NoSQL para servir ambos patrones de consulta sin usar `ALLOW FILTERING`, manteniendo la consistencia eventual."*

### 5. Modelado de Relaciones Muchos-a-Muchos
> *"¿Cómo modelarías una relación de **'Seguidores/Seguidos'** en un sistema distribuido como DynamoDB? Necesito una estructura que soporte millones de usuarios sin que una cuenta famosa bloquee un nodo entero debido al volumen de tráfico."*

---

### 💡 Consejos para el experto en NoSQL:
*   **Queries Primero:** En NoSQL, no diseñas los datos y luego haces preguntas. Primero defines las **preguntas (access patterns)** y luego diseñas las tablas que las responden con una sola lectura.
*   **La Partición es el Rey:** El objetivo número uno es la distribución uniforme. Nunca uses claves de partición con pocos valores únicos (ej. "estado" o "género").
*   **Olvida los Joins:** Los joins son costosos en términos de CPU y red en sistemas distribuidos. En su lugar, **denormaliza** y pre-escribe los datos ya unidos en el momento de la inserción.
*   **Consistencia Eventual:** Acepta que los datos pueden tardar milisegundos en replicarse por todo el clúster. Diseña tu aplicación para tolerar la consistencia eventual a cambio de una escalabilidad infinita.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**. Esta es una skill de consultoría técnica especializada.
*   **Tecnologías:** Optimizado para **Cassandra, ScyllaDB y DynamoDB**.
*   **Diferenciador:** A diferencia del modelado relacional, aquí el almacenamiento es barato y el tiempo de computación (consultas complejas) es caro. El diseño se optimiza para minimizar el trabajo del servidor en el momento de la lectura.
