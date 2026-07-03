# Casos de Uso: Code Documentation & Generate

Esta skill convierte a Antigravity en un arquitecto de documentación técnica. Su objetivo es generar automáticamente documentación completa, profesional y fácil de mantener directamente a partir de tu código fuente.

### 1. Generación Automática de Documentación de API
> *"Analiza todos los endpoints en la carpeta `routes/` y genérame un archivo `API.md` completo. Incluye las rutas, los métodos HTTP, los parámetros requeridos, ejemplos de peticiones y las posibles respuestas de error."*

### 2. Creación de Guías de Usuario Técnico (Getting Started)
> *"Basándote en el archivo `package.json` y la estructura de este proyecto, crea una guía de inicio rápido (`README.md`). Explica cómo instalar las dependencias, cómo configurar las variables de entorno necesarias y cómo ejecutar el proyecto en modo desarrollo y producción."*

### 3. Documentación de Arquitectura de Carpeta (Project Map)
> *"Genérame un documento de 'Arquitectura del Proyecto' que describa para qué sirve cada carpeta principal (`src`, `lib`, `config`, etc.) y cuál es la responsabilidad de cada una dentro del flujo general de la aplicación."*

### 4. Estandarización de Documentación en todo el Repositorio
> *"Revisa todos los archivos `.md` de documentación que tenemos actualmente. Asegúrate de que todos sigan el mismo estilo, que la terminología técnica sea consistente y añade una tabla de contenidos automática a los archivos que sean muy largos."*

### 5. Documentación de Modelos de Base de Datos
> *"Analiza nuestros modelos de Prisma (o Mongoose) en `models/` y crea una referencia técnica que explique cada tabla, sus campos, los tipos de datos y las relaciones entre ellas. Úsalo para crear un archivo `DATABASE_SCHEMA.md`."*

---

### 💡 Consejos para una documentación perfecta:
*   **Audiencia:** Especifica siempre para quién es el documento (ej. "para desarrolladores que van a usar mi librería" vs "para el equipo de DevOps que va a desplegarla").
*   **Sincronización:** Pide a Antigravity que extraiga la información directamente de los comentarios del código (como JSDoc o docstrings) para que la documentación siempre sea fiel a la realidad.
*   **Formatos:** Puedes pedir los documentos en Markdown, HTML o incluso que te ayude a configurar herramientas como Swagger o Docusaurus.
*   **Seguridad:** La skill filtrará automáticamente secretos, URLs internas o datos sensibles para evitar exponerlos en la documentación pública.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**. No requiere servicios externos.
*   **Uso:** Funciona analizando los archivos de tu repositorio actual. Solo tienes que indicar qué tipo de documento quieres generar (README, API, Guía de instalación, etc.).
*   **Mantenimiento:** Puedes pedirle a Antigravity que "actualice la documentación" cada vez que hagas cambios importantes en el código para mantenerla siempre al día.
