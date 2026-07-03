# Casos de Uso: FastAPI Pro

Esta skill te permite trabajar con un experto en FastAPI para construir APIs asíncronas de alto rendimiento utilizando los patrones más modernos de Python, SQLAlchemy 2.0 y Pydantic V2.

### 1. Construcción de Microservicios Asíncronos
> *"Crea un microservicio con **FastAPI** que utilice **SQLAlchemy 2.0 asíncrono** y **asyncpg**. Implementa un endpoint para buscar usuarios con filtrado complejo y asegúrate de que el acceso a datos sea completamente no bloqueante."*

### 2. Autenticación JWT y Seguridad Moderna
> *"Implementa un sistema de autenticación completo con **OAuth2 y JWT**. Necesito gestión de Access Tokens y Refresh Tokens, protección de rutas mediante dependencias (`Depends`) y control de acceso basado en roles (RBAC) con tipos anotados (`Annotated`)."*

### 3. Comunicación en Tiempo Real con WebSockets
> *"Diseña un sistema de **chat en tiempo real** utilizando WebSockets de FastAPI y **Redis Pub/Sub** para la comunicación entre múltiples instancias del servidor. Asegúrate de manejar correctamente la conexión y desconexión de clientes."*

### 4. Procesamiento en Segundo Plano (Background Tasks)
> *"Tengo un endpoint que genera reportes pesados. Configura **BackgroundTasks** nativos de FastAPI para devolver una respuesta inmediata al usuario mientras el reporte se genera en segundo plano. También, enséñame cómo integrarlo con **Celery** si el volumen de tareas crece."*

### 5. Documentación y Validación Avanzada (Pydantic V2)
> *"Crea modelos de **Pydantic V2** para una API de pedidos. Utiliza validadores personalizados para asegurar que la fecha de entrega sea posterior a la de pedido y personaliza la documentación OpenAPI para añadir ejemplos realistas y descripciones detalladas de los campos."*

---

### 💡 Consejos para el experto en FastAPI:
*   **Annotated Everywhere:** Usa `Annotated` para definir tus dependencias y metadatos de Pydantic. Hace que el código sea más limpio, legible y compatible con herramientas de análisis estático.
*   **Async con Sentido:** No uses `async def` para funciones que realizan operaciones bloqueantes (como llamadas a librerías síncronas). En esos casos, usa `def` normal y deja que FastAPI gestione el hilo de ejecución para no bloquear el bucle de eventos.
*   **Inyección de Dependencias:** Aprovecha el potente sistema de inyección de dependencias de FastAPI para gestionar sesiones de base de datos, autenticación y configuración de forma modular y testable.
*   **Pydantic Settings:** Gestiona la configuración de tu aplicación (como variables de entorno) mediante `pydantic-settings`. Te da validación inmediata al arrancar el servidor.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Stack Principal:** FastAPI, SQLAlchemy 2.0, Pydantic V2, Alembic, Uvicorn/Gunicorn.
*   **Pruebas:** Experto en `pytest` con `pytest-asyncio` y `httpx` para tests rápidos y fiables.
*   **Contenerización:** Docker con builds multi-etapa optimizados para Python.
