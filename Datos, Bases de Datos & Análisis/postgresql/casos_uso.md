# Casos de Uso: PostgreSQL Table Design

Esta skill se especializa en el diseño de tablas y esquemas específicos para PostgreSQL, aplicando las mejores prácticas en tipos de datos, restricciones, indexación avanzada y características de última generación de Postgres.

### 1. Diseño de Esquema Relacional Robusto
> *"Diseña las tablas para un sistema de **gestión de usuarios y suscripciones**. Asegúrate de usar los mejores tipos de datos de Postgres (como `BIGINT IDENTITY` para IDs y `TIMESTAMPTZ` para fechas) e implementa las restricciones de integridad necesarias."*

### 2. Modelado de Datos Semi-estructurados (JSONB)
> *"Tengo una tabla de 'productos' donde cada uno tiene atributos muy diferentes. Explícame cómo usar una columna **JSONB** de forma eficiente, qué índices GIN debería crear para buscar por atributos internos y cuándo debería extraer un campo a una columna generada para mejorar el rendimiento."*

### 3. Implementación de Búsqueda de Texto Completo (FTS)
> *"Configura un sistema de **búsqueda de texto completo** para mi blog. Necesito crear una columna `tsvector` que combine el título y el contenido, y un índice GIN que permita realizar búsquedas rápidas con soporte para el idioma español."*

### 4. Estrategia de Particionamiento para Grandes Volúmenes
> *"Mi tabla de logs está creciendo demasiado rápido (millones de filas al día). Ayúdame a implementar **particionamiento declarativo por rango (RANGE)** basado en el campo `created_at` para que podamos purgar datos antiguos fácilmente sin bloquear la base de datos."*

### 5. Configuración de Seguridad Granular (RLS)
> *"Diseña una política de **Seguridad a Nivel de Fila (RLS)** para una aplicación multi-inquilino. Los usuarios solo deben poder ver y editar los registros que pertenezcan a su `tenant_id`. Enséñame a habilitar RLS y crear la política de acceso adecuada."*

---

### 💡 Consejos para el diseño en Postgres:
*   **Identificadores Identidad:** Prefiere `BIGINT GENERATED ALWAYS AS IDENTITY` sobre el antiguo tipo `SERIAL`. Es más estándar y seguro ante errores de inserción manual.
*   **Índices en FK:** Postgres **no indexa automáticamente** las claves foráneas. Añade siempre un índice a tus columnas FK para evitar escaneos secuenciales en los JOINS.
*   **TEXT sobre VARCHAR:** En Postgres, `TEXT`, `VARCHAR` y `VARCHAR(n)` tienen la misma eficiencia interna. Usa `TEXT` por defecto y añade restricciones `CHECK` si realmente necesitas limitar la longitud.
*   **Zonas Horarias:** Usa siempre `TIMESTAMPTZ`. Almacena el tiempo absoluto y deja que Postgres gestione la conversión según la zona horaria del cliente o servidor.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**. Esta es una guía técnica de diseño SQL.
*   **Compatibilidad:** Optimizado para versiones modernas de PostgreSQL (v12 a v17+).
*   **Extensiones recomendadas:** Con conocimiento en extensiones clave como `pg_trgm` (búsqueda difusa), `pgvector` (IA/embeddings) y `PostGIS` (GEOSPATIAL).
