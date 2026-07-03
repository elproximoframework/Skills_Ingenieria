# Casos de Uso: Node.js Best Practices

Esta skill no se trata de copiar código, sino de aprender a **pensar y tomar decisiones** arquitectónicas correctas en el ecosistema Node.js de 2025. Te ayuda a elegir el framework adecuado, diseñar patrones asíncronos eficientes y aplicar principios de seguridad de primer nivel basados en el contexto de tu proyecto.

### 1. Selección de Framework según el Contexto
> *"Estoy empezando un proyecto que se desplegará en **Cloudflare Workers**. ¿Qué framework me recomiendas para tener arranques en frío (cold starts) mínimos y un rendimiento óptimo en el edge? Ayúdame a configurar la estructura base."* (Respuesta: Hono)

### 2. Diseño de Arquitectura por Capas
> *"Mi proyecto está creciendo y el código de las rutas se está volviendo inmanejable. Ayúdame a refactorizarlo siguiendo una **arquitectura de capas (Controller → Service → Repository)** para separar la lógica de negocio de los detalles de HTTP y de la base de datos."*

### 3. Estrategia de Gestión de Errores Profesional
> *"Diseña un sistema de **gestión de errores centralizado**. Necesito clases de error personalizadas (`ApiError`, `ValidationError`), un middleware que capture todo y devuelva respuestas consistentes al usuario, y un sistema de logs que registre el stack trace completo para depuración interna."*

### 4. Optimización del Event Loop y Tareas Pesadas
> *"Tengo una función que procesa imágenes y bloquea el servidor, haciendo que otras peticiones tarden mucho en responder. Ayúdame a identificar el problema y enséñame a delegar esta tarea de carga intensa (CPU-bound) a **Worker Threads** o a un proceso externo."*

### 5. Validación de Datos en las Fronteras (Boundaries)
> *"¿Dónde debería validar los datos en mi aplicación? Ayúdame a implementar una estrategia de **'fail-fast'** utilizando **Zod** para validar la entrada en los endpoints de la API, las variables de entorno al arrancar y las respuestas de APIs externas antes de procesarlas."*

---

### 💡 Principios de decisión en Node.js:
*   **Edge vs Server:** ¿Vas a desplegar en Vercel/Edge? Usa **Hono**. ¿Buscas máximo rendimiento en un servidor tradicional? Usa **Fastify**. ¿Necesitas el ecosistema más grande y estable? Usa **Express**.
*   **Think, don't copy:** No siempre la misma solución es la mejor. Evalúa si necesitas TypeScript nativo (Node 22+), si Bun es una opción para tu caso, o si ESM es preferible sobre CommonJS.
*   **Validación Exhaustiva:** No confíes en nada que venga de fuera. Valida `req.body`, `req.params`, `req.query`, headers y hasta las variables de entorno.
*   **Seguridad por Capas:** La seguridad no es un plugin, es una mentalidad. Valida entradas, usa consultas parametrizadas, hashea contraseñas con Argon2 y audita tus dependencias regularmente.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Enfoque:** Guía de toma de decisiones y principios de ingeniería.
*   **Actualizado:** Patrones y recomendaciones para **Node.js 22+** y el panorama web de 2025.
*   **Herramientas:** Familiaridad con Hono, Fastify, NestJS, Express, Zod, Vitest y Sentry.
