# Casos de Uso: Postgres Best Practices

Esta skill es una guía exhaustiva de optimización y mejores prácticas para PostgreSQL, basada en los estándares de rendimiento de Supabase. Te ayuda a escribir consultas más rápidas, diseñar esquemas seguros y configurar tu base de datos para el éxito.

### 1. Optimización de Consultas Lentas
> *"Tengo esta consulta SQL que tarda más de 2 segundos en ejecutarse. Revisa si le faltan **índices**, si hay escaneos secuenciales innecesarios y propón una versión optimizada siguiendo las reglas de `query-performance`."*

### 2. Diseño de Seguridad con RLS (Row-Level Security)
> *"Ayúdame a configurar políticas de **Seguridad a Nivel de Fila (RLS)** en mi tabla de 'documentos' para que los usuarios solo puedan ver sus propios archivos. Asegúrate de que las políticas sean eficientes y no degraden el rendimiento."*

### 3. Gestión Eficiente de Conexiones
> *"Nuestra aplicación está alcanzando el límite de conexiones de Postgres. Explícame cómo configurar un **pooler de conexiones** (como PgBouncer) y qué ajustes debemos hacer en nuestra arquitectura para manejar picos de tráfico."*

### 4. Uso de Índices Parciales y Avanzados
> *"Tengo una tabla con millones de filas, pero la mayoría tiene un estado 'archivado'. Guíame para crear un **índice parcial** que solo cubra las filas activas, ahorrando espacio en disco y acelerando las búsquedas frecuentes."*

### 5. Prevención de Bloqueos (Locking Issues)
> *"Estoy teniendo problemas de bloqueos cuando realizo actualizaciones masivas. Enséñame a usar comandos como `SKIP LOCKED` o cómo reestructurar mis transacciones para evitar el 'lock contention' en tablas críticas."*

---

### 💡 Consejos para expertos en Postgres:
*   **Explain Analyze:** Siempre que optimicemos una consulta, pídeme que analice el plan de ejecución con `EXPLAIN ANALYZE`. Es la única forma de saber qué está haciendo realmente la base de datos.
*   **Índices con Cabeza:** No añadas índices a todas las columnas. Cada índice ralentiza las inserciones y ocupa espacio. Usa índices solo donde el beneficio en lectura sea claro.
*   **Tipos de Datos Correctos:** Usar `jsonb` es genial para flexibilidad, pero para datos estructurados con esquemas fijos, las columnas relacionales estándar siempre serán más rápidas y seguras.
*   **Actualizaciones Menores:** Mantener tu versión de Postgres al día te da acceso a mejoras de rendimiento automáticas en el optimizador de consultas.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**. Basado en guías de código abierto de Supabase.
*   **Contenido:** Acceso a reglas específicas en carpetas como `rules/query-*.md` y `rules/schema-*.md`.
*   **Compatibilidad:** Aplicable a cualquier instancia de PostgreSQL, ya sea en local, RDS, Supabase, Neon o servidores dedicados.
