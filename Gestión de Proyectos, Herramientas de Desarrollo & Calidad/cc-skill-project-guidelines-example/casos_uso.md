# Casos de Uso: Project Guidelines Skill (Plantilla de Ejemplo)

Esta skill actúa como una **plantilla y guía de referencia** para definir los estándares, la arquitectura y los flujos de trabajo específicos de un proyecto. Utilizala como punto de partida para crear "Project Skills" personalizadas que aseguren que cualquier colaborador (incluyendo la IA) siga las mismas reglas, patrones de código y requisitos de calidad en un repositorio específico.

### 1. Definición de la Pila Tecnológica y Arquitectura
> *"Utiliza esta skill como base para documentar la **Arquitectura del Proyecto**. Define los componentes del Frontend (ej. Next.js 15), Backend (ej. FastAPI), Base de Datos (ej. Supabase) e Integraciones de IA (ej. Claude API). Asegúrate de incluir un diagrama de servicios y el flujo de comunicación entre ellos para que el equipo tenga una visión clara del sistema."*

### 2. Estandarización de la Estructura de Archivos
> *"Aplica la estructura de carpetas definida en esta guía para cualquier nuevo proyecto. Define dónde residen los **routers, modelos, servicios, componentes UI, hooks y configuraciones**. Esto ayuda a mantener la consistencia en el repositorio y facilita la navegación y el mantenimiento del código a largo plazo."*

### 3. Implementación de Patrones de Código Reutilizables
> *"Copia y adapta los **patrones de código** de esta skill para tu proyecto. Incluye ejemplos probados de: (1) Formatos de respuesta de API estandarizados, (2) Llamadas a la API desde el Frontend con manejo de errores, (3) Integraciones estructuradas con modelos de IA y (4) Hooks personalizados de React para la gestión del estado de carga y errores."*

### 4. Definición de Requisitos de Pruebas (Testing)
> *"Establece las reglas de **Testing** del proyecto siguiendo los ejemplos de esta skill. Especifica cómo ejecutar las pruebas de Backend con `pytest`, cómo realizar pruebas de Frontend con `React Testing Library` y cómo estructurar los casos de prueba para asegurar una cobertura mínima del 80% y prevenir regresiones en la lógica de negocio."*

### 5. Flujo de Trabajo de Despliegue y Reglas Críticas
> *"Implementa la **Lista de Verificación (Checklist) Pre-Despliegue** y las reglas críticas del proyecto. Define que no se permiten `console.log` en producción, que la inmutabilidad es obligatoria, que se debe seguir TDD (Test-Driven Development) y que los archivos deben mantenerse pequeños (máximo 800 líneas) para asegurar la legibilidad del código."*

---

### 💡 Secretos de las Guías de Proyecto:
*   **La IA es Mejor con Contexto:** Al proporcionar una skill de guías del proyecto, la IA dejará de adivinar y empezará a escribir código que se ajusta perfectamente a tus estándares, reduciendo drásticamente el tiempo de revisión de código.
*   **Documenta para Humanos y Máquinas:** Los fragmentos de código listos para copiar y pegar son la mejor documentación. Si la IA tiene un ejemplo de cómo quieres que sea una respuesta de API, lo replicará fielmente en cada nuevo endpoint.
*   **Seguridad y Secretos:** Incluye siempre en tus guías la prohibición explícita de subir secretos (claves de API, contraseñas) al repositorio y define cómo deben manejarse mediante variables de entorno para una seguridad total.
*   **Evolución Continua:** Las guías del proyecto no son estáticas. A medida que el proyecto crece o se descubren mejores formas de hacer las cosas, actualiza esta skill para que todo el equipo (y la IA) esté alineado con las últimas prácticas.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Uso:** Sirve como plantilla para crear el archivo `SKILL.md` específico de tu repositorio.
*   **Componentes:** Arquitectura, estructura de archivos, patrones de código (Python/TS), requisitos de testing y guías de despliegue.
*   **Enfoque:** Consistencia, calidad de código y agilidad en el desarrollo colaborativo.
