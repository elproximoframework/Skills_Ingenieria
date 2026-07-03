# Casos de Uso: Claimable Postgres

Esta skill permite aprovisionar bases de datos de PostgreSQL instantáneas y temporales sin necesidad de registros, tarjetas de crédito ni configuraciones complejas. Ideal para prototipado rápido, demostraciones y entornos de prueba.

### 1. Despliegue Instantáneo para Prototipos
> *"Necesito una base de datos PostgreSQL para probar mi nueva aplicación de 'Lista de Tareas'. Crea una instancia rápida, dame la **DATABASE_URL** y configúrala automáticamente en mi archivo `.env`."*

### 2. Entorno de Pruebas con Datos Iniciales (Seeding)
> *"Aprovisiona una base de datos temporal y ejecuta este script `schema.sql` para crear las tablas necesarias. Quiero que la base de datos esté lista para usar en menos de 10 segundos."*

### 3. Migración y Pruebas de Esquema
> *"Crea una base de datos Postgres de usar y tirar para probar unas migraciones de **Prisma**. Dame tanto la URL de conexión con pooler como la conexión directa para poder ejecutar los comandos de migración sin riesgo."*

### 4. Compartir una Demo Dinámica
> *"Voy a hacer una demostración rápida de una API. Crea una base de datos en la nube, dame el enlace de conexión y también el **Claim URL** para que pueda guardarla permanentemente en mi cuenta de Neon si decido conservarla después de la demo."*

### 5. Integración en Proyectos Vite
> *"Configura mi proyecto Vite para que aprovisione automáticamente una base de datos Postgres de Neon si no encuentra una variable de entorno `DATABASE_URL` al iniciar el servidor de desarrollo."*

---

### 💡 Consejos para el uso de Claimable Postgres:
*   **Temporalidad:** Las bases de datos que no se reclaman (unclaimed) caducan automáticamente a las **72 horas**. Si quieres conservarla para siempre, abre el `claim_url` y regístrate en Neon.
*   **Seguridad:** Una vez que escribamos la URL en tu archivo `.env`, asegúrate de que dicho archivo esté en tu `.gitignore` para no subir las credenciales a repositorios públicos.
*   **Velocidad:** Es la forma más rápida del mundo de conseguir un Postgres real. No hay tiempos de espera de aprovisionamiento; es prácticamente instantáneo.
*   **Límites:** Las bases de datos temporales tienen un almacenamiento limitado (100 MB). Son perfectas para desarrollo, pero para producción te recomendaré una cuenta de Neon estándar.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**. No requiere tarjeta de crédito ni cuenta previa.
*   **Métodos de Uso:** Se puede usar mediante API (curl), CLI (`npx get-db@latest`) o SDK para Node.js.
*   **Ubicación:** Las bases de datos se crean por defecto en la región `us-east-2` (AWS).
*   **Estado:** Puedes consultar si tu base de datos ha sido reclamada mediante el comando `check status` de la API.
