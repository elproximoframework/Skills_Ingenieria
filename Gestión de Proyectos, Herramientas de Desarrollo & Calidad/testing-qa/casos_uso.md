# Casos de Uso: Testing & QA Workflow Bundle - Garantía de Calidad Integral

Esta skill es un paquete (bundle) que orquesta flujos de trabajo completos para pruebas y garantía de calidad (QA). Cubre todas las capas de la pirámide de pruebas: desde tests unitarios e integración hasta pruebas E2E, automatización de navegadores, ingeniería de rendimiento y puertas de calidad (quality gates) para asegurar un software listo para producción.

### 1. Definición de Estrategia de Pruebas y TDD
> *"Utiliza el **bundle de Testing/QA** para diseñar nuestra estrategia de calidad. Define los frameworks necesarios (Jest, pytest, Playwright), establece los objetivos de cobertura de código (mínimo 80%) e implementa un flujo de trabajo de Desarrollo Guiado por Pruebas (TDD) para las nuevas funcionalidades del núcleo del sistema."*

### 2. Pruebas Unitarias e Integración Automatizadas
> *"Implementa la capa de **Unit e Integration Testing**. Escribe tests unitarios con Jest o pytest, configura el sistema de mocking para aislar componentes, mide la cobertura actual y asegúrate de que todos los tests pasen automáticamente en nuestro pipeline de integración continua (CI) antes de cada merge."*

### 3. Automatización de Pruebas Extremo a Extremo (E2E)
> *"Configura las **pruebas E2E** con Playwright para los flujos críticos del usuario, como el registro y el proceso de pago. Diseña escenarios reales, automatiza la ejecución en navegadores headless, implementa pruebas de regresión visual para detectar cambios inesperados en la UI y captura capturas de pantalla de los fallos encontrados."*

### 4. Ingeniería de Rendimiento y Benchmarking
> *"Activa el rol de **Performance Engineer** para evaluar la salud del sistema bajo carga. Realiza un perfilado del rendimiento de la aplicación, identifica cuellos de botella en el tiempo de respuesta, mide el consumo de recursos de los servicios críticos y propón optimizaciones basadas en datos reales de benchmarking."*

### 5. Configuración de Puertas de Calidad (Quality Gates)
> *"Establece las **puertas de calidad** obligatorias para el proyecto. Configura linters y formateadores automáticos, define métricas de calidad que bloqueen el despliegue si los tests fallan o si se detectan vulnerabilidades de seguridad en el escaneo estático (SAST), y realiza una verificación final exhaustiva antes de completar la tarea."*

---

### 💡 Secretos del Experto en QA:
*   **Respeta la Pirámide de Pruebas:** No intentes probar todo con E2E, ya que son lentos y frágiles. Mantén una base sólida de tests unitarios (70%), una capa media de integración (20%) y solo un 10% de pruebas E2E para los caminos críticos ("happy paths").
*   **Automatiza lo Repetitivo:** Si tienes que probar algo manualmente más de dos veces, automatízalo. La automatización no solo ahorra tiempo, sino que elimina el error humano y asegura que las regresiones se detecten al instante.
*   **Prueba los Escenarios de Error:** Un buen QA no solo verifica que el sistema funcione cuando todo va bien, sino cómo reacciona cuando algo falla (ej. base de datos caída, API externa lenta, entrada de datos inválida).
*   **Calidad como Cultura:** Las puertas de calidad no deben verse como un obstáculo, sino como un seguro de vida para tu código. Una implementación limpia y bien probada reduce drásticamente el tiempo dedicado a arreglar bugs en producción y mejora la moral del equipo.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Herramientas integradas:** Jest, Vitest, pytest, Playwright, Cypress, Sentry, SonarQube, Docker, GitHub Actions, etc.
*   **Fases incluidas:** Estrategia, Unit Testing, Integración, E2E, Automatización de Navegadores, Rendimiento, Code Review y Quality Gates.
*   **Enfoque:** Software robusto, libre de errores y con alto rendimiento garantizado.
