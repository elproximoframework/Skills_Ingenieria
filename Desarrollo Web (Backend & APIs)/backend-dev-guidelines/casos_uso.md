# Casos de Uso: Backend Development Guidelines

Esta skill define los estándares de desarrollo backend (Node.js + Express + TypeScript) para construir sistemas predecibles, observables y mantenibles. No son sugerencias, sino reglas de ingeniería para aplicaciones de grado de producción.

### 1. Implementación de Arquitectura por Capas
> *"Ayúdame a crear un nuevo módulo de **'Inventario'**. Asegúrate de seguir estrictamente el flujo: **Rutas → Controladores → Servicios → Repositorios**. No quiero lógica de negocio en las rutas ni acceso directo a la base de datos desde los controladores."*

### 2. Validación de Entrada con Zod
> *"Crea un esquema de validación con **Zod** para el registro de usuarios. Debe validar que el email sea correcto, que la contraseña tenga al menos 8 caracteres y que los campos opcionales tengan valores por defecto si no se envían."*

### 3. Gestión Centralizada de Errores y Sentry
> *"Configura el **BaseController** para que todos mis controladores lo extiendan. Asegúrate de que cualquier error sea capturado automáticamente por **Sentry** con `captureException` antes de devolver una respuesta de error estandarizada al cliente."*

### 4. Inyección de Dependencias y Testabilidad
> *"Refactoriza mi `UserService` para que use **Inyección de Dependencias**. El servicio debe recibir el `UserRepository` en el constructor para que podamos mockearlo fácilmente en las pruebas unitarias que vamos a escribir a continuación."*

### 5. Configuración Unificada (unifiedConfig)
> *"Necesito añadir una nueva variable para la **API Key de Stripe**. Agrégala al sistema `unifiedConfig` para que no tenga que usar `process.env` directamente en ningún lugar del código, manteniendo el tipado fuerte en toda la configuración."*

---

### 💡 Reglas de Oro del Ingeniero Senior:
*   **Capas Sagradas:** Nunca te saltes una capa. Los servicios deciden la lógica, los repositorios hablan con la DB y los controladores solo coordinan la petición y la respuesta.
*   **Validar es Obligatorio:** Si un dato viene de fuera (body, params, query), **debe** pasar por un validador Zod antes de ser procesado.
*   **Configuración Única:** Olvida `process.env`. Usa siempre la configuración unificada para tener una única fuente de verdad tipada.
*   **Observabilidad:** Si algo falla en producción y no aparece en Sentry con un trazo completo, la implementación ha fallado. Cada ruta crítica debe ser observable.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**. Guía de estándares de ingeniería.
*   **Stack:** Optimizado para Node.js, Express, TypeScript, Prisma y Zod.
*   **Propósito:** Microservicios con tráfico real y alta exigencia de fiabilidad.
*   **Índice BFRI:** Antes de empezar, calcularemos el índice de factibilidad y riesgo (BFRI) para asegurar que el cambio sea seguro.
