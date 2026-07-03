# Casos de Uso: Backend Development Patterns

Esta skill proporciona patrones de arquitectura backend y mejores prácticas para construir aplicaciones escalables y mantenibles en el lado del servidor, enfocándose en Node.js, Express y rutas de API en Next.js.

### 1. Implementación del Patrón Repositorio
> *"Ayúdame a abstraer la lógica de acceso a datos de mi aplicación. Quiero crear un **Repositorio de Usuarios** que oculte los detalles de la base de datos (Supabase/Prisma) y permita que los servicios interactúen con el modelo de datos de forma limpia."*

### 2. Prevención de Problemas de Rendimiento (N+1 Queries)
> *"Analiza este bucle donde consulto el 'creador' de cada 'post' de forma individual. Ayúdame a optimizarlo utilizando un patrón de **Batch Fetch (Carga por lotes)** para reducir el número de llamadas a la base de datos de N a solo 1."*

### 3. Estrategias de Caché con Redis
> *"Diseña una capa de caché para mi repositorio de productos utilizando el patrón **Cache-Aside con Redis**. Necesito que la aplicación busque primero en la caché, maneje los fallos de caché (cache misses) y gestione la invalidación cuando un producto se actualiza."*

### 4. Gestión de Errores Centralizada y Reintentos
> *"Crea un **manejador de errores global** para mi API de Next.js. También, implementa una función de utilidad para realizar peticiones externas con **reintentos automáticos y 'Exponential Backoff'** para manejar fallos temporales de red."*

### 5. Control de Acceso Basado en Roles (RBAC)
> *"Implementa un sistema de **RBAC** donde pueda definir permisos específicos (read, write, delete) para roles de 'admin', 'moderador' y 'usuario'. Crea un middleware o decorador que proteja mis rutas de API basándose en estos permisos."*

---

### 💡 Patrones clave para el backend:
*   **Separación de Responsabilidades:** Mantén los controladores para la coordinación, la capa de servicios para la lógica de negocio y los repositorios para la persistencia.
*   **Diseño RESTful:** Utiliza URLs basadas en recursos (ej. `/api/orders/:id`) y los métodos HTTP adecuados para que tu API sea predecible y estándar.
*   **Middlewares:** Usa middlewares para tareas transversales como la autenticación, el registro de logs (logging) y la validación de esquemas (con Zod).
*   **Rate Limiting:** Protege tus endpoints de abusos implementando límites de tasa, ya sea en memoria para proyectos pequeños o con Redis para sistemas distribuidos.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Tecnologías:** Optimizado para **Node.js, Express, Next.js, Supabase y Redis**.
*   **Salida Esperada:** Ejemplos de código en TypeScript que siguen patrones de diseño sólidos (Repository, Service Layer, Middleware, etc.).
