# Directorio de Skills de Ingeniería

**¡Bienvenido a la carpeta de skills de ingeniería!** Aquí residen más de **337 skills** especializadas diseñadas para enseñar a los asistentes de Inteligencia Artificial a realizar tareas específicas en campos como el desarrollo de software, la electrónica, el diseño de producto, la analítica de datos, y más.

---

## ¿Qué son las Skills?

Las **skills** (habilidades) son conjuntos de instrucciones estructuradas que actúan como módulos de conocimiento experto para la IA. Permiten que tu asistente de IA adopte un rol especializado (por ejemplo, experto en firmware de microcontroladores, optimizador de base de datos o redactor técnico) en el momento en que se le solicita.

---

## Estructura del Directorio

El directorio se organiza por áreas temáticas para facilitar su mantenimiento y exploración. Cada skill se ubica en su propia subcarpeta dentro de una categoría, con la siguiente estructura estándar:

```
Skills_Ingenieria/
├── <Categoría>/
│   ├── <nombre-de-la-skill>/  # Carpeta individual de la skill
│   │   ├── SKILL.md           # Definición principal de la skill (Requerido)
│   │   ├── scripts/           # Scripts auxiliares (Opcional)
│   │   ├── examples/          # Ejemplos de uso (Opcional)
│   │   └── resources/         # Plantillas y recursos (Opcional)
```

> [!NOTE]
> El único archivo estrictamente necesario para que una skill funcione es `SKILL.md`. Todo lo demás es opcional y sirve para dar soporte al comportamiento del asistente.

---

## Cómo Utilizar las Skills

### Paso 1: Instalación de las Skills
Asegúrate de copiar las carpetas de las skills que desees utilizar en el directorio de configuración de tu agente de IA (por ejemplo, `.agents/skills/`, `.gemini/skills/` o `.claude/skills/`).

### Paso 2: Invocación en el Chat
Para activar una skill durante una conversación con tu asistente, utiliza el símbolo `@` seguido del identificador de la skill:

```
@brainstorming ayúdame a estructurar la arquitectura de mi micro-servicio
```
o
```
@stripe-integration configura la pasarela de pagos para el checkout
```

### Paso 3: Asistencia Especializada
El asistente cargará las instrucciones y directrices contenidas en el `SKILL.md` correspondiente, comportándose como un experto en esa materia específica.

---

## Categorías y Skills Disponibles

Actualmente disponemos de **337 skills** clasificadas en **16 categorías**. A continuación se detallan todas las herramientas organizadas por su carpeta contenedora:

### 1. Automatización de Herramientas & Integraciones (ComposioMCP)
Automatización programática de plataformas y flujos de trabajo de terceros utilizando Model Context Protocol (MCP) a través de Composio.

- **`@asana-automation`**: Automatiza tareas, proyectos, secciones, equipos y espacios de trabajo en Asana.
- **`@bamboohr-automation`**: Automatiza la gestión de empleados, tiempo libre, beneficios y actualizaciones en BambooHR.
- **`@basecamp-automation`**: Gestiona proyectos, listas de tareas pendientes, mensajes y equipos en Basecamp.
- **`@clickup-automation`**: Automatiza la gestión de tareas, espacios, carpetas y comentarios en ClickUp.
- **`@gmail-automation`**: Permite enviar, buscar y gestionar correos electrónicos de Gmail de forma automática.
- **`@google-drive-automation`**: Gestiona archivos y carpetas de Google Drive de manera programática.
- **`@instagram-automation`**: Automatiza publicaciones, carruseles y estadísticas de Instagram.
- **`@mailchimp-automation`**: Automatiza campañas de correo, audiencias y análisis en Mailchimp.
- **`@mcp-builder`**: Guía detallada para construir servidores MCP que integren herramientas externas con LLMs.
- **`@miro-automation`**: Crea y organiza elementos, notas adhesivas y tableros colaborativos en Miro.
- **`@slack-automation`**: Envía mensajes, gestiona canales, busca conversaciones e hilos de Slack programáticamente.
- **`@youtube-automation`**: Automatiza subida de vídeos, listas de reproducción y comentarios en YouTube.

### 2. Creación de Contenido, Documentación & Educación
Redacción técnica, resúmenes automatizados y pipelines de producción audiovisual.

- **`@audio-transcriber`**: Transforma grabaciones de audio en documentación Markdown con resúmenes inteligentes mediante IA.
- **`@blog-writing-guide`**: Escribe y revisa posts técnicos para blogs de ingeniería con un alto estándar de calidad.
- **`@code-documentation-code-explain`**: Explica códigos y algoritmos complejos mediante narrativas claras y diagramas paso a paso.
- **`@code-documentation-doc-generate`**: Genera documentación de APIs, diagramas de arquitectura e instrucciones de usuario a partir del código.
- **`@content-creator`**: Crea contenido de marketing optimizado para SEO con consistencia en la voz de la marca.
- **`@copy-editing`**: Edición, corrección y pulido de estilo de textos de marketing.
- **`@daily-news-report`**: Extrae información de URLs predefinidas y genera reportes diarios de noticias tecnológicas en Markdown.
- **`@doc-coauthoring`**: Flujo de trabajo estructurado para co-escribir propuestas y especificaciones técnicas.
- **`@docs-architect`**: Analiza bases de código existentes para construir manuales técnicos detallados y ebooks de arquitectura.
- **`@internal-comms-community`**: Redacción y plantillas de comunicación interna para empresas y equipos.
- **`@scientific-writing`**: Redacción estructurada de artículos científicos siguiendo el formato IMRAD.
- **`@tutorial-engineer`**: Crea tutoriales educativos paso a paso y guías prácticas de código.
- **`@youtube-ai-noticias-pipeline`**: Pipeline completo para el canal de noticias de Inteligencia Artificial (guion, audio con ElevenLabs, edición con ffmpeg).
- **`@youtube-espacio-pipeline`**: Pipeline completo para el canal de noticias del espacio (NASA, SpaceX, ESA, etc.) en español de España.
- **`@youtube-spacex-pipeline`**: Procesamiento automatizado de vídeos y noticias exclusivas de SpaceX en español.
- **`@youtube-summarizer`**: Genera resúmenes analíticos profundos de vídeos de YouTube a partir de su transcripción.

### 3. Datos, Bases de Datos & Análisis
Modelado, optimización de consultas y frameworks de análisis.

- **`@alpha-vantage`**: Acceso a datos de mercado financiero histórico y en tiempo real a través de API.
- **`@astropy`**: Cálculos cosmológicos, análisis y manipulación de datos astronómicos con Python.
- **`@backtesting-frameworks`**: Diseño y ejecución de sistemas de prueba (backtesting) para algoritmos de inversión.
- **`@claimable-postgres`**: Despliegue de bases de datos Postgres temporales instantáneas mediante pg.new (Neon).
- **`@database-architect`**: Diseño de capas de datos, modelado de esquemas y selección de tecnologías.
- **`@nosql-expert`**: Diseño de tabla única y prevención de problemas de particionado en Cassandra y DynamoDB.
- **`@postgres-best-practices`**: Buenas prácticas de rendimiento y optimización de Postgres procedentes de Supabase.
- **`@postgresql`**: Diseño detallado de esquemas relacionales, tipos de datos e índices en PostgreSQL.

### 4. Desarrollo Web (Backend & APIs)
Arquitectura y programación de servidores, APIs y microservicios.

- **`@api-design-principles`**: Principios de diseño para construir APIs REST y GraphQL robustas y limpias.
- **`@api-documentation-generator`**: Autogeneración de documentación interactiva de APIs a partir de su implementación.
- **`@auth-implementation-patterns`**: Integración segura de flujos de autenticación (JWT, OAuth2, RBAC).
- **`@backend-architect`**: Diseño de sistemas distribuidos, arquitecturas de microservicios y APIs escalables.
- **`@backend-dev-guidelines`**: Directrices de desarrollo backend en Express y TypeScript con repositorios Prisma.
- **`@backend-development-feature-development`**: Orquestación del ciclo completo de desarrollo de nuevas funcionalidades backend.
- **`@c-pro`**: Desarrollo eficiente y seguro en C con manejo manual de memoria.
- **`@cc-skill-backend-patterns`**: Patrones de APIs optimizadas y bases de datos para Node.js, Express y Next.js.
- **`@cpp-pro`**: Codificación idiomática y moderna en C++ (RAII, STL, plantillas y optimización).
- **`@csharp-pro`**: Desarrollo avanzado en C# e implementación de patrones empresariales en .NET.
- **`@dotnet-architect`**: Arquitectura empresarial con C#, ASP.NET Core, Entity Framework y Dapper.
- **`@fastapi-pro`**: APIs asíncronas de alto rendimiento con FastAPI, SQLAlchemy 2.0 y Pydantic V2.
- **`@fastapi-templates`**: Plantillas estructuradas de inicio rápido en FastAPI listas para producción.
- **`@nodejs-backend-patterns`**: Diseño de middlewares, controladores y acceso a base de datos en Node.js (Express/Fastify).
- **`@nodejs-best-practices`**: Principios y toma de decisiones arquitectónicas en Node.js.
- **`@python-fastapi-development`**: Desarrollo de extremo a extremo en Python FastAPI con validación Pydantic.

### 5. Desarrollo Web (Frontend & Diseño)
Diseño de interfaces modernas, animaciones y desarrollo web interactivo.

- **`@3d-web-experience`**: Creación de mundos e interfaces web 3D utilizando Three.js, React Three Fiber y WebGL.
- **`@android-jetpack-compose-expert`**: Diseño de interfaces móviles nativas con Jetpack Compose y Material Design 3.
- **`@animejs-animation`**: Animación fluida e interactiva en la web mediante Anime.js.
- **`@building-native-ui`**: Diseño y maquetación de aplicaciones nativas usando Expo Router.
- **`@cc-skill-frontend-patterns`**: Patrones de arquitectura frontend, gestión de estados y optimización de renderizado en React/Next.js.
- **`@electron-development`**: Aplicaciones multiplataforma de escritorio utilizando Electron y empaquetado seguro.
- **`@fixing-metadata`**: Optimización de etiquetas de metadatos y SEO en aplicaciones frontend.
- **`@frontend-developer`**: Desarrollo en React 19, Next.js 15 y estructuración de maquetas responsivas.
- **`@frontend-slides`**: Generación de presentaciones animadas interactivas en HTML y CSS.
- **`@interactive-portfolio`**: Diseño y desarrollo de portafolios interactivos de alta conversión profesional.
- **`@magic-animator`**: Animación de elementos gráficos e iconos para branding y redes sociales.
- **`@nanobanana-ppt-skills`**: Análisis y estructuración de diapositivas con imágenes generadas por IA.
- **`@nextjs-app-router-patterns`**: Dominio de Server Components, streaming de datos y enrutado dinámico en Next.js.
- **`@nextjs-best-practices`**: Directrices de Vercel para el desarrollo de alto rendimiento con Next.js App Router.
- **`@pptx-official`**: Creación, lectura y modificación de archivos de PowerPoint de manera programática.
- **`@product-design`**: Diseño de interfaz de usuario de nivel excepcional estilo Apple, sistemas visuales y handoff.
- **`@product-inventor`**: Conjunción de diseño visual, UX flow, psicología y código de front-end avanzado.
- **`@react-best-practices`**: Buenas prácticas oficiales de renderizado, hooks y hooks personalizados en React.
- **`@remotion`**: Edición de vídeo mediante programación utilizando React y Remotion.
- **`@screenshots`**: Automatización de capturas de pantalla para marketing mediante Playwright.
- **`@senior-fullstack`**: Scaffolding y arquitectura completa de aplicaciones web de producción (React, Next.js, Postgres).

### 6. DevOps, Infraestructura, Seguridad & Rendimiento
Despliegue, scripting en Bash, contenedores, seguridad en el código y monitorización.

- **`@appdeploy`**: Script de despliegue automatizado de aplicaciones web y almacenamiento en la nube.
- **`@application-performance-performance-optimization`**: Optimización de recursos y análisis de cuellos de botella en la red y base de datos.
- **`@bash-defensive-patterns`**: Programación robusta en Bash con control de excepciones y tolerancias en producción.
- **`@bash-linux`**: Gestión de terminales y tuberías avanzadas bajo sistemas Linux/macOS.
- **`@cc-skill-security-review`**: Listas de control de vulnerabilidades de seguridad comunes en integraciones web.
- **`@cicd-automation-workflow-automate`**: Diseño y optimización de automatizaciones CI/CD mediante GitHub Actions.
- **`@docker-expert`**: Orquestación de contenedores, compilaciones eficientes multi-stage y uso de Docker Compose.
- **`@frontend-security-coder`**: Prevención de ataques del lado del cliente, tales como XSS y sanitización de DOM.
- **`@observability-engineer`**: Configuración de observabilidad, trazas distribuidas e ingesta de logs en sistemas reales.
- **`@observability-monitoring-monitor-setup`**: Cuadros de mando y reglas de alerta para la monitorización de infraestructura.
- **`@performance-engineer`**: Análisis de rendimiento y optimización de latencias en entornos de producción.
- **`@vercel-automation`**: Control automatizado de dominios, despliegues e integraciones en Vercel.

### 7. E-commerce & Pagos
Integración financiera, facturación automatizada y procesamiento seguro.

- **`@billing-automation`**: Diseño de sistemas de cobros recurrentes y planes de suscripción complejos.
- **`@payment-integration`**: Pasarelas de pago genéricas con cumplimiento normativo PCI.
- **`@paypal-integration`**: Gestión de Checkout rápido, cobros puntuales y reembolsos con la API de PayPal.
- **`@stripe-integration`**: Integración experta de flujos de pago, suscripciones y control de webhooks con Stripe.

### 8. Gestión de Producto, Negocios & Crecimiento
Dirección de producto, Growth Hacking y métricas financieras de SaaS.

- **`@ab-test-setup`**: Definición de pruebas A/B robustas, análisis de significación estadística y segmentación.
- **`@business-analyst`**: Modelos de predicción financiera e integración de KPI's en tiempo real.
- **`@competitor-alternatives`**: Generación de páginas competitivas comparativas optimizadas para posicionamiento SEO.
- **`@google-analytics-automation`**: Consultas y exportación automatizada de datos clave de tráfico e interacción en GA4.
- **`@growth-engine`**: Estrategia integral de crecimiento de usuarios, CRM, embudos y loops de recomendación.
- **`@hr-pro`**: Gestión ética de procesos de selección de personal, onboarding y retención de talento técnico.
- **`@marketing-ideas`**: Priorización y viabilidad de ideas de marketing según el modelo de puntuación de SaaS.
- **`@micro-saas-launcher`**: Ciclos rápidos de lanzamiento de productos Micro-SaaS para creadores de software indie.
- **`@monetization`**: Experimentos de fijación de precios, estrategias freemium y mitigación de bajas de usuarios.
- **`@paywall-upgrade-cro`**: Optimización de pasarelas de pago integradas dentro del producto y optimización del CRO.
- **`@product-manager`**: Marco metodológico para Product Managers que incluye 30 marcos de trabajo y fórmulas métricas de negocio.
- **`@product-manager-toolkit`**: Plantillas para PRDs, entrevistas exploratorias y priorización bajo modelo RICE.
- **`@programmatic-seo`**: Creación automatizada de páginas de aterrizaje a escala estructurada para SEO.
- **`@seo-content-auditor`**: Auditorías integrales de contenido evaluando las directrices de calidad de Google (E-E-A-T).
- **`@startup-analyst`**: Elaboración de modelos de negocio y análisis de mercado para empresas tecnológicas incipientes.

### 9. Gestión de Proyectos, Herramientas de Desarrollo & Calidad
Flujos de desarrollo ágil, Clean Code, TDD, depuración y control de commits.

- **`@analyze-project`**: Análisis posterior a las sesiones de desarrollo para prevenir problemas de re-trabajo y deuda técnica.
- **`@architect-review`**: Evaluaciones de arquitectura técnica y diagramado de dependencias del software.
- **`@ask-questions-if-underspecified`**: Flujo para clarificar dudas de diseño y alcance técnico antes de modificar código.
- **`@brainstorming`**: Sesiones colaborativas estructuradas de ideación técnica.
- **`@bug-hunter`**: Búsqueda e identificación metódica de bugs desde su manifestación visual hasta la causa raíz en base de código.
- **`@build`**: Flujos y configuraciones avanzadas para compilar y construir software de forma rápida y limpia.
- **`@cc-skill-project-guidelines-example`**: Estándar de ejemplo para integrar guías de estilo internas.
- **`@clarity-gate`**: Análisis preventivo de claridad de requerimientos técnicos.
- **`@clean-code`**: Código limpio basado en los principios de Robert C. Martin para asegurar mantenibilidad futura.
- **`@closed-loop-delivery`**: Flujo de desarrollo enfocado a satisfacer criterios de aceptación sin re-intervención del usuario.
- **`@code-review-checklist`**: Guías de revisión de código respecto a legibilidad, rendimiento y fugas de recursos.
- **`@commit`**: **Uso Mandatorio** para crear commits formales con convención de Sentry y commits convencionales.
- **`@comprehensive-review-full-review`**: Revisiones exhaustivas de grandes bloques de código.
- **`@concise-planning`**: Planificación atómica y checklists claros para tareas de ingeniería.
- **`@conductor-manage`**: Gestión de recursos de audio y vídeo.
- **`@conductor-validator`**: Validador de consistencia y completitud de ficheros de orquestación.
- **`@debugger`**: Diagnóstico de fallos en tests locales y comportamiento inesperado de variables.
- **`@debugging-strategies`**: Técnicas metodológicas avanzadas de depuración y profiling del sistema.
- **`@development`**: Flujo integrado de tareas de frontend, backend y desarrollo móvil.
- **`@diary`**: Registrador automatizado de contexto y notas en el desarrollo de proyectos múltiples.
- **`@environment-setup-guide`**: Plantillas estructuradas de guías de configuración de entorno para nuevos desarrolladores.
- **`@error-diagnostics-error-trace`**: Implementación de trazas de error robustas.
- **`@executing-plans`**: Ejecución estructurada y supervisada de planes de desarrollo en el repositorio.
- **`@incident-runbook-templates`**: Plantillas y planes de contingencia para resolver caídas de servicio.
- **`@nerdzao-elite`**: Fusión avanzada de desarrollo sénior con TDD, clean code y validación visual exacta.
- **`@spec-to-code-compliance`**: Auditoría de concordancia entre especificaciones escritas y código real para blockchain.
- **`@testing-qa`**: Marco integral de pruebas unitarias, de integración y extremo a extremo (E2E).

### 10. IA, Machine Learning & Agentes
Construcción de agentes inteligentes autónomos, optimización e ingeniería de prompts.

- **`@agent-orchestration-multi-agent-optimize`**: Optimización del coste y distribución de carga en arquitecturas multi-agente.
- **`@agent-tool-builder`**: Creación de herramientas precisas y seguras para agentes LLM evitando alucinaciones.
- **`@ai-agents-architect`**: Estructuración de la memoria, planificación y herramientas de agentes de IA autónomos.
- **`@ai-engineer`**: Implementación de arquitecturas RAG avanzadas, almacenamiento vectorial y llamadas a modelos.
- **`@app-builder`**: Orquestación y codificación completa de aplicaciones a partir de lenguaje natural.
- **`@claude-scientific-skills`**: Técnicas avanzadas de razonamiento e investigación experimental.
- **`@computer-use-agents`**: Desarrollo de agentes capaces de interactuar a través de ratón y teclado con interfaces gráficas.
- **`@debugging-toolkit-smart-debug`**: Asistencia inteligente asistida por IA en procesos de depuración rápida.
- **`@deep-research`**: Investigación profunda automatizada en la web mediante el motor de Gemini Deep Research.
- **`@enhance-prompt`**: Mejora y estructuración de descripciones visuales para que sean interpretadas óptimamente por IAs de UI.
- **`@error-diagnostics-smart-debug`**: Ayuda inteligente basada en LLMs para la diagnosis de fallos.
- **`@fal-audio`**: Transcripción y síntesis de voz mediante los modelos avanzados de fal.ai.
- **`@fal-generate`**: Producción de imágenes y contenido en vídeo usando los endpoints de fal.ai.
- **`@ml-engineer`**: Entrenamiento, despliegue y validación de modelos con PyTorch y TensorFlow.
- **`@podcast-generation`**: Generación de podcasts realistas de forma interactiva con los endpoints de GPT.
- **`@project-development`**: Análisis de costes y factibilidad de implementación de modelos LLM.
- **`@skill-creator`**: Automatización de la creación y prueba de nuevas skills (ficheros `SKILL.md`).

### 11. Ingeniería, Manufactura & Embebidos (Odoo & Firmware)
Electrónica, firmware, control de producción y personalización ERP.

- **`@arm-cortex-expert`**: Firmware seguro y drivers eficientes para microcontroladores ARM Cortex-M.
- **`@binary-analysis-patterns`**: Ingeniería inversa e identificación de patrones de código en binarios compilados.
- **`@firmware-analyst`**: Análisis de firmware embebido, auditoría de seguridad IoT e ingeniería inversa de hardware.
- **`@odoo-inventory-optimizer`**: Reglas de inventario, rutas múltiples y valoración de stock en Odoo ERP.
- **`@odoo-manufacturing-advisor`**: Configuración de centros de trabajo, listas de materiales (BoM) y planificación MRP en Odoo.
- **`@odoo-module-developer`**: Creación, desarrollo y herencia de módulos y vistas dentro de Odoo.
- **`@production-scheduling`**: Optimización de secuencias de trabajos y eliminación de cuellos de botella en manufactura.
- **`@quality-nonconformance`**: Gestión de no conformidades, trazabilidad y acciones correctivas (CAPA) en plantas de producción.

### 12. Otros & Utilidades
Herramientas misceláneas y optimizadores de tareas comunes.

- **`@file-organizer`**: Organización automática del sistema de archivos a través del análisis conceptual del contenido.
- **`@instagram`**: Publicación, analítica avanzada y gestión de comentarios en cuentas de negocio de Instagram.
- **`@interview-coach`**: Preparación sistemática para entrevistas de empleo y desarrollo de marca profesional.
- **`@mermaid-expert`**: Creación de diagramas UML, diagramas de flujo y secuencias utilizando Mermaid.js.
- **`@pdf-official`**: Fusión, división, extracción de texto y rellenado de formularios en archivos PDF de forma automática.
- **`@tech-interview-prep`**: Preparación para entrevistas técnicas con especialización en Electrónica, Software e IA.

### 13. Simulaciones de Personalidad (Personas)
Personas simuladas con alta fidelidad para brainstorming y entrevistas simuladas.

- **`@bill-gates`**: Perspectiva y asesoramiento basado en el pragmatismo tecnológico y analítico de Bill Gates.
- **`@elon-musk`**: Simulación del estilo comunicativo y resolución de problemas por primeros principios de Elon Musk.

### 14. Sin Categoría  Otros
- **`@social-content`**: Generación, curación y optimización de contenido adaptado para redes profesionales (LinkedIn, Twitter/X).

### 15. Normativas, Calidad (QM/QA) & Seguridad (Compliance)
Cumplimiento normativo, seguridad de la información, auditorías y certificaciones de calidad (ISO, FDA, CAPA, SOC2, GDPR).

- **`@ai-act-readiness`**: Preparación para cumplir con la regulación del AI Act de la Unión Europea.
- **`@capa-officer`**: Gestión sistemática de acciones correctivas y preventivas (CAPA) en ingeniería y desarrollo.
- **`@fda-consultant-specialist`**: Asesoría y preparación para cumplir con los estándares de la FDA en productos de salud y software.
- **`@fda-qsr-audit-prep`**: Preparación detallada de auditorías bajo la regulación FDA QSR.
- **`@gdpr-audit-prep` / `@gdpr-dsgvo-expert`**: Cumplimiento del Reglamento General de Protección de Datos (GDPR/DSGVO).
- **`@iso13485-audit-prep` / `@quality-manager-qms-iso13485`**: Gestión de calidad y auditorías para dispositivos médicos según ISO 13485.
- **`@iso27001-audit-prep` / `@information-security-manager-iso27001`**: Auditoría e implementación de sistemas de seguridad de la información ISO 27001.
- **`@iso42001-specialist`**: Especialista en la norma ISO 42001 para sistemas de gestión de Inteligencia Artificial.
- **`@isms-audit-expert`**: Experto en auditoría de Sistemas de Gestión de Seguridad de la Información (ISMS).
- **`@mdr-745-specialist`**: Cumplimiento del Reglamento de Dispositivos Médicos (MDR 2017/745) de la UE.
- **`@qms-audit-expert`**: Auditoría de Sistemas de Gestión de Calidad (QMS).
- **`@quality-documentation-manager`**: Control, estructuración y auditoría de documentación de calidad en ingeniería.
- **`@quality-manager-qmr`**: Rol de representante de la dirección en sistemas de gestión de calidad (QMR).
- **`@risk-management-specialist`**: Identificación y mitigación de riesgos técnicos y operativos en proyectos.
- **`@soc2-audit-prep` / `@soc2-compliance`**: Preparación técnica y organizativa para auditorías de cumplimiento SOC2.

### 16. Investigación, Desarrollo (R&D) & Patentes
Revisión bibliográfica, redacción académica, gestión de subvenciones y propiedad intelectual.

- **`@clinical-research`**: Diseño de protocolos, recopilación y análisis de datos en investigación clínica.
- **`@grants`**: Identificación, redacción de propuestas y gestión de subvenciones para proyectos de I+D.
- **`@litreview`**: Análisis metodológico y revisión de literatura científica en papers académicos.
- **`@patent`**: Análisis de patentes, viabilidad técnica, redacción de solicitudes e investigación de propiedad intelectual.
- **`@product-research`**: Investigación y benchmarking técnico profundo para el diseño y mejora de productos.

---

## Cómo Crear una Nueva Skill

Para expandir el ecosistema y definir un nuevo conjunto de instrucciones expertas:

1. Crea una carpeta dentro de la categoría adecuada con el nombre representativo en minúsculas y separado por guiones (ej. `mi-nueva-herramienta`).
2. Crea un archivo `SKILL.md` dentro de ella.
3. Rellena la estructura obligatoria con su correspondiente **Frontmatter** y las secciones principales:

```markdown
---
name: nombre-de-la-skill
description: "Breve resumen de lo que enseña a hacer al asistente"
---

# Título de la Skill

## Resumen
[Descripción del contexto y utilidad]

## Cuándo Utilizar
- Utilizar cuando [escenario 1]
- Utilizar cuando [escenario 2]

## Instrucciones de Ejecución
[Directrices detalladas paso a paso para que el asistente de IA las siga fielmente]

## Ejemplos
[Ejemplos concretos de código, comandos o textos de salida]
```

> [!TIP]
> Puedes utilizar el asistente junto con la skill `@skill-creator` para automatizar la generación de la estructura y validar que el archivo cumpla con todos los requisitos sintácticos oficiales.

---

**¿Necesitas soporte?** Si tienes dudas sobre la configuración o el funcionamiento de alguna skill, consulta el [Seguimiento.md](file:///D:/PropuestaCanalYoutube/2026-07-02-SkillsElectronica/Seguimiento.md) en la carpeta raíz.
