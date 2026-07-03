# Casos de Uso: FastAPI Templates

Esta skill te ayuda a crear rápidamente la estructura de proyectos FastAPI listos para producción, incluyendo patrones asíncronos, inyección de dependencias, gestión de middleware y mejores prácticas de arquitectura.

### 1. Inicialización de un Proyecto Base (Boilerplate)
> *"Crea una **estructura de proyecto FastAPI** completa. Necesito carpetas para rutas, modelos, esquemas de Pydantic, servicios y configuración. Incluye un archivo `main.py` bien estructurado y un sistema de gestión de variables de entorno."*

### 2. Configuración de API con PostgreSQL (Async)
> *"Genera una plantilla de proyecto que integre **FastAPI con PostgreSQL** de forma asíncrona. Incluye la configuración de la sesión de base de datos, un ejemplo de modelo SQLAlchemy 2.0 y el sistema de migraciones con **Alembic**."*

### 3. Plantilla para Microservicios Escalables
> *"Diseña la estructura de un microservicio que incluya **Dockerfile** optimizado, archivos de configuración para Kubernetes (`deployment.yaml`, `service.yaml`) y un sistema de logging estructurado listo para desplegar."*

### 4. Boilerplate de Seguridad y Autenticación
> *"Crea un punto de partida para una API que ya tenga configurado el **flujo de login con JWT**, los middlewares de CORS, y la protección de endpoints basada en roles y dependencias anotadas."*

### 5. Estructura para Testing Automatizado
> *"Configura la estructura de carpetas para **tests con Pytest**. Incluye un archivo `conftest.py` con fixtures para una base de datos de pruebas (usando SQLite en memoria o Docker temporal) y un ejemplo de test de integración."*

---

### 💡 Consejos para usar las plantillas:
*   **Modularidad:** No pongas todo en `main.py`. Usa `APIRouter` para separar tus rutas en diferentes archivos por funcionalidad (ej. `auth.py`, `users.py`, `orders.py`).
*   **Configuración Tipada:** Usa siempre `Pydantic Settings` para leer tus archivos `.env`. Te avisará inmediatamente si falta alguna variable crítica antes de que la aplicación falle en runtime.
*   **Docker Multi-stage:** Nuestras plantillas de Docker usan "multi-stage builds" para asegurar que la imagen final sea lo más pequeña y segura posible, conteniendo solo lo necesario para ejecutar la app.
*   **Alembic Nativo:** No dejes que SQLAlchemy cree las tablas automáticamente en producción. Usa siempre las migraciones de Alembic contenidas en nuestras plantillas para tener un historial de cambios en tu esquema.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Contenido:** Acceso a patrones detallados y ejemplos en `resources/implementation-playbook.md`.
*   **Tecnologías:** Optimizado para Python 3.10+, FastAPI, Pydantic V2, SQLAlchemy 2.0, Tortoise ORM o Beanie (MongoDB).
