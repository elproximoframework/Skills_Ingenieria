# Casos de Uso: Python FastAPI Development (Workflow)

Este es un workflow especializado (categoría `granular-workflow-bundle`) para construir backends de Python listos para producción con FastAPI. Guía el proceso a través de 8 fases críticas, desde el andamiaje inicial y el diseño de la base de datos hasta las pruebas automatizadas y el despliegue en contenedores.

### 1. Creación Integral de un Backend de FastAPI
> *"Quiero construir una API para una **plataforma de e-learning**. Utiliza el workflow completo de **FastAPI Development** para guiarme en la creación del proyecto, el diseño del esquema de PostgreSQL con SQLAlchemy 2.0 y la implementación de los primeros routers de API."*

### 2. Diseño de Capa de Datos y Migraciones
> *"Usa la **Fase 2** de este workflow para diseñar los modelos de **SQLAlchemy y Pydantic** para mi sistema de gestión de inventarios. Asegúrate de configurar **Alembic** para que podamos manejar las migraciones de la base de datos de forma profesional desde el principio."*

### 3. Implementación de Seguridad y Autenticación
> *"Sigue la **Fase 4** para integrar un sistema de **autenticación JWT** en nuestra API de FastAPI. Necesito implementar el registro de usuarios con hash de contraseñas de forma segura y proteger los endpoints sensibles mediante dependencias de FastAPI."*

### 4. Ciclo de Vida de Calidad (Testing y Documentación)
> *"Estamos listos para finalizar la funcionalidad de 'Pagados'. Usa las **Fases 6 y 7** para escribir los tests de integración con **pytest**, generar la cobertura de código y asegurar que la **documentación OpenAPI** sea completa y precisa."*

### 5. Contenerización y Preparación para Producción
> *"Usa la **Fase 8** de este workflow con la ayuda del experto en Docker para **contenerizar mi aplicación de FastAPI**. Crea un Dockerfile multi-etapa optimizado y configura un archivo `docker-compose.yaml` que incluya la API y la base de datos PostgreSQL."*

---

### 💡 Fases del Workflow:
1.  **Project Setup:** Andamiaje con uv/poetry y estructura profesional.
2.  **Database Setup:** Diseño de esquema, SQLAlchemy 2.0 y Alembic.
3.  **API Routes:** Operaciones CRUD, validación con Pydantic y routers modulares.
4.  **Authentication:** Login, JWT, OAuth2 y middlewares de seguridad.
5.  **Error Handling:** Excepciones personalizadas y respuestas estandarizadas.
6.  **Testing:** Tests unitarios y de integración con `pytest`.
7.  **Documentation:** OpenAPI, ejemplos de uso y versionado.
8.  **Deployment:** Docker, CI/CD y configuraciones de producción.

---

### ⚙️ Requisitos y Tecnologías
*   **Suscripción:** **Totalmente gratuito**. Orquesta múltiples sub-skills.
*   **Tecnologías:** FastAPI, Python 3.11+, SQLAlchemy 2.0, Pydantic V2, PostgreSQL, Alembic, Docker y pytest.
*   **Métricas de Calidad:** Apunta a una cobertura de tests >80%, tipado estricto con mypy y código limpio con ruff.
