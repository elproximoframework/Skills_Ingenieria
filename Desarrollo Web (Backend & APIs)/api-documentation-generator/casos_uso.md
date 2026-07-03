# Casos de Uso: API Documentation Generator

Esta skill permite generar documentación técnica automatizada, clara y profesional para tus APIs. Convierte el código de tu backend en guías de referencia para desarrolladores que incluyen endpoints, parámetros, ejemplos en múltiples lenguajes y explicaciones detalladas de errores.

### 1. Generación de Documentación de Endpoints (REST)
> *"Analiza mis controladores de Node.js y genera una página de documentación en Markdown para la entidad **'Usuarios'**. Incluye el método HTTP, la URL, los parámetros requeridos y ejemplos de respuesta tanto de éxito (200) como de error (400, 401)."*

### 2. Creación de Especificaciones OpenAPI (Swagger)
> *"Basándote en mi código de FastAPI, genera un archivo **`openapi.yaml`** completo. Asegúrate de definir los esquemas de los modelos, los requisitos de autenticación Bearer y las descripciones de cada operación para que pueda importarlo directamente en Swagger UI."*

### 3. Guías de Autenticación y Seguridad
> *"Escribe una sección de **'Primeros Pasos'** para la documentación de mi API que explique detalladamente cómo obtener un JWT Token, cómo incluirlo en los headers de las peticiones y cómo renovar el token usando el Refresh Token."*

### 4. Ejemplos de Código Multilenguaje
> *"Para el endpoint de **'Crear Pedido'**, genera ejemplos de peticiones reales utilizando **cURL**, **JavaScript (fetch)** y **Python (requests)**. Asegúrate de incluir datos de ejemplo realistas en el cuerpo de la petición."*

### 5. Documentación de Esquemas GraphQL
> *"Analiza mi servidor GraphQL y genera una guía de referencia para la **Query 'searchProducts'**. Explica cada uno de los argumentos disponibles, los tipos de datos que devuelven y añade un ejemplo de consulta compleja con fragmentos."*

---

### 💡 Consejos para una documentación de API excelente:
*   **Sincronización:** Para evitar que la documentación se quede obsoleta, pídeme que la genere a partir de los comentarios y anotaciones de tu código siempre que hagas cambios importantes.
*   **Errores Detallados:** No te limites a poner "404 Not Found". Documenta qué escenario específico causa ese error y cómo el desarrollador puede solucionarlo.
*   **Datos Realistas:** Evita usar "test" o "foo" en los ejemplos. Usa nombres, correos y fechas que parezcan reales para que el desarrollador entienda mejor el contexto de los datos.
*   **Colección de Postman:** Además de Markdown, puedo ayudarte a crear la estructura para una colección de Postman, facilitando enormemente las pruebas iniciales para cualquier desarrollador que se incorpore al proyecto.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**. Esta es una herramienta de generación de contenido técnico.
*   **Formatos soportados:** Markdown, HTML, YAML/JSON (OpenAPI), Postman Collections.
*   **Tecnologías:** Compatible con cualquier backend (Node.js, Python, Go, PHP, Java, etc.) mediante el análisis estático de rutas y modelos.
