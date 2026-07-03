# Casos de Uso: API Design Principles

Esta skill proporciona principios maestros para el diseño de APIs (REST y GraphQL), permitiéndote construir interfaces intuitivas, escalables y fáciles de usar que facilitan el trabajo de los desarrolladores y la integración de sistemas.

### 1. Diseño de Arquitectura RESTful
> *"Estoy diseñando una API para una **plataforma de gestión de proyectos**. Ayúdame a definir los recursos (users, projects, tasks) y utiliza los métodos HTTP correctos (GET, POST, PUT, DELETE). Asegúrate de que las URLs sean semánticas y fáciles de entender."*

### 2. Migración a GraphQL
> *"Tenemos una API REST que sufre de **over-fetching** (trae demasiados datos innecesarios). Ayúdame a diseñar un esquema GraphQL con tipos, consultas (queries) y mutaciones que permitan a los clientes pedir exactamente lo que necesitan."*

### 3. Estrategia de Versionado y Errores
> *"¿Cuál es la mejor forma de versionar mi API sin romper la compatibilidad para los clientes actuales? Además, diseña una estructura de **mensajes de error estandarizada** que incluya códigos internos y mensajes útiles para los desarrolladores."*

### 4. Implementación de Paginación y Filtrado
> *"Diseña un sistema de **paginación basado en cursores** para una lista de millones de transacciones. También necesito definir cómo debe el cliente enviar filtros complejos (ej. rango de fechas, categorías) a través de la URL de forma limpia."*

### 5. Definición de Contratos de API
> *"Ayúdame a redactar una especificación **OpenAPI (Swagger)** para mi nuevo servicio de autenticación. Incluye la definición de los esquemas de entrada y salida, así como los diferentes escenarios de respuesta (201 Created, 401 Unauthorized, 422 Validation Error)."*

---

### 💡 Consejos para el diseño de APIs:
*   **Consistencia es Clave:** Usa siempre las mismas convenciones de nombres (ej. `camelCase` o `snake_case`) y las mismas estructuras de respuesta en todos tus endpoints.
*   **Códigos de Estado HTTP:** No inventes significados. Usa `200` para OK, `201` para éxito al crear, `400` para errores del cliente y `500` para errores del servidor.
*   **Documentación Viva:** Una API sin documentación es como un coche sin manual. Usa herramientas como Swagger/OpenAPI para que la documentación se genere o valide a partir del código.
*   **Seguridad desde el Inicio:** Define claramente cómo se maneja la autenticación (ej. Bearer Tokens, OAuth2) y cómo se protegen los recursos sensibles desde la fase de diseño.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**. Esta es una skill de principios de diseño y arquitectura.
*   **Paradigmas:** Experto tanto en **REST** (arquitectura basada en recursos) como en **GraphQL** (arquitectura basada en tipos y grafos).
*   **Documentación Adicional:** Consulta `resources/implementation-playbook.md` para ver checklists de revisión y plantillas de diseño.
