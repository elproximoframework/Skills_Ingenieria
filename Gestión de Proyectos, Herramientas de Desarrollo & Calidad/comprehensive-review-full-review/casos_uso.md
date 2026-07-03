# Casos de Uso: Comprehensive Review - Revisión Integral Multi-Agente

Esta skill técnica orquesta una revisión de código exhaustiva y multidimensional utilizando múltiples agentes especializados en fases secuenciales. A diferencia de una revisión simple, este flujo analiza la calidad del código, la arquitectura, la seguridad, el rendimiento, las pruebas y la documentación, consolidando los hallazgos en un informe accionable con prioridades claras de remediación.

### 1. Revisión de Calidad y Arquitectura (Fase 1)
> *"Inicia una **Revisión Integral** de los servicios de backend. Orquesta agentes especializados para analizar la complejidad del código (Clean Code), la deuda técnica y las métricas de SonarQube, mientras otro agente evalúa la arquitectura (DDD, límites de microservicios) para detectar acoplamientos inapropiados o deriva arquitectónica."*

### 2. Auditoría de Seguridad y Rendimiento (Fase 2)
> *"Ejecuta una auditoría de **seguridad y rendimiento** detallada. Analiza vulnerabilidades siguiendo el OWASP Top 10, escanea dependencias con Snyk y detecta secretos expuestos. Paralelamente, perfila el código en busca de cuellos de botella de CPU/memoria y optimiza las consultas de base de datos (problemas N+1), incorporando los hallazgos arquitectónicos de la fase previa."*

### 3. Evaluación de Pruebas y Documentación (Fase 3)
> *"Analiza nuestra **estrategia de pruebas y documentación**. Evalúa la cobertura de tests unitarios e integrales, la densidad de aserciones y la pirámide de pruebas. Verifica que la documentación de la API (OpenAPI/Swagger) y los registros de decisiones (ADRs) reflejen fielmente la implementación técnica y los hallazgos de seguridad encontrados."*

### 4. Cumplimiento de Mejores Prácticas y DevOps (Fase 4)
> *"Verifica el cumplimiento de las **mejores prácticas del framework** (ej. React hooks, Python PEP8) y revisa nuestro pipeline de CI/CD. Evalúa las estrategias de despliegue (Blue-Green, Canary), la infraestructura como código y los procedimientos de respuesta ante incidentes, asegurando que el flujo de trabajo soporte despliegues seguros de los cambios revisados."*

### 5. Informe Consolidado de Revisión (P0 a P3)
> *"Genera el **Informe Consolidado de Revisión**. Clasifica los hallazgos en Críticos (P0: vulnerabilidades CVSS > 7.0, pérdida de datos), Alta Prioridad (P1: cuellos de botella, falta de pruebas críticas), Media Prioridad (P2: gaps de documentación) y Baja Prioridad (P3: violaciones de estilo), proporcionando una guía de remediación clara para el equipo."*

---

### 💡 Secretos de la Revisión Integral Multi-Agente:
*   **Orquestación en Paralelo:** El uso de múltiples agentes permite cubrir dimensiones que un solo revisor pasaría por alto. Mientras uno se enfoca en la sintaxis, otro puede estar analizando riesgos de seguridad en el diseño o ineficiencias en el acceso a datos.
*   **Contexto Acumulativo:** Cada fase de la revisión utiliza los hallazgos de las fases anteriores. Por ejemplo, la revisión de seguridad utiliza el mapa de arquitectura para identificar superficies de ataque específicas en los límites de los servicios.
*   **Priorización Basada en Riesgo:** No todos los errores tienen el mismo impacto. Esta skill filtra el ruido de los "code smells" menores para destacar primero las vulnerabilidades que ponen en riesgo la estabilidad de la producción o la seguridad de los datos.
*   **Métrica de Éxito Real:** La revisión no termina al encontrar fallos, sino cuando se entrega un plan de acción priorizado que el equipo puede integrar en su próximo sprint, con métricas claras de mejora.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Opciones de foco:** `--security-focus`, `--performance-critical`, `--tdd-review`, `--metrics-report`.
*   **Herramientas integradas:** SonarQube, CodeQL, Semgrep, Snyk/Trivy, GitLeaks, OpenAPI/Swagger.
*   **Entregables:** Cuadro de mando de métricas de calidad, reporte de vulnerabilidades, análisis de cuellos de botella y plan de acción priorizado por niveles (P0 a P3).
