# Casos de Uso: Node.js Backend Patterns

Esta skill proporciona una guía completa para construir servicios backend en Node.js listos para producción. Cubre desde el uso de frameworks populares como Express o Fastify hasta la implementación de patrones arquitectónicos avanzados y mejores prácticas de seguridad.

### 1. Creación de una API REST Escalable
> *"Diseña una API con **Express y TypeScript** para una aplicación de blogs. Implementa un sistema de rutas modular, usa middlewares para el registro de logs y asegúrate de que todas las respuestas de la API tengan un formato JSON consistente."*

### 2. Implementación de Middleware Personalizado
> *"Crea un **middleware de autenticación** que valide un token JWT en el header de las peticiones. Si el token es válido, debe añadir la información del usuario al objeto `req` para que esté disponible en los siguientes controladores de ruta."*

### 3. Gestión Eficiente de la Base de Datos
> *"Ayúdame a integrar **Prisma o TypeORM** en mi proyecto de Node.js. Necesito configurar la conexión, definir los modelos y crear una función que realice una transacción compleja afectando a dos tablas diferentes (ej. descontar saldo y crear pedido)."*

### 4. Procesamiento de Tareas en Segundo Plano
> *"Configura un sistema de colas utilizando **BullMQ y Redis**. Quiero que mi backend de Node.js pueda añadir tareas pesadas (como el envío masivo de correos o procesamiento de imágenes) a una cola para que las procese un worker de forma asíncrona."*

### 5. Aplicaciones en Tiempo Real con Socket.io
> *"Implementa un servidor de **WebSockets con Socket.io** para recibir notificaciones en tiempo real en mi aplicación. Configura 'salas' (rooms) para que los mensajes solo se envíen a los usuarios que pertenecen a un grupo específico."*

---

### 💡 Consejos para el backend con Node.js:
*   **Event Loop no Bloqueante:** Nunca realices operaciones computacionales pesadas de forma síncrona en el hilo principal. Usa `worker threads` o delega el trabajo a servicios externos para mantener la API receptiva.
*   **Seguridad con Helmet:** Utiliza siempre el middleware `helmet()` para configurar automáticamente las cabeceras HTTP de seguridad más habituales y proteger tu app de ataques comunes.
*   **Variables de Entorno:** Nunca hardcodees secretos (como API keys o contraseñas de DB). Usa un archivo `.env` y la librería `dotenv` para cargar la configuración de forma segura.
*   **Graceful Shutdown:** Implementa un cierre ordenado de tu servidor que espere a que las peticiones activas terminen y cierre las conexiones a la base de datos antes de finalizar el proceso de Node.js.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Frameworks compatibles:** Express, Fastify, NestJS, Koa.
*   **Herramientas recomendadas:** TypeScript, Prisma, BullMQ, Redis, JWT.
*   **Documentación Adicional:** Consulta `resources/implementation-playbook.md` para ver ejemplos de código y diagramas de arquitectura.
