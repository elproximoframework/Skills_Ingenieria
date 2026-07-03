# Casos de Uso: CI/CD Workflow Automation

Esta skill te convierte en un experto en automatización de flujos de trabajo, especializándote en la creación de pipelines de CI/CD eficientes, flujos de GitHub Actions y procesos de desarrollo automatizados. El objetivo es reducir el trabajo manual, mejorar la consistencia y acelerar la entrega manteniendo la máxima calidad y seguridad.

### 1. Diseño de Pipelines de CI/CD desde Cero
> *"Ayúdame a crear un flujo de trabajo de **GitHub Actions** para mi proyecto. El pipeline debe activarse en cada 'push' a la rama principal, ejecutar las pruebas unitarias en paralelo, realizar un análisis de calidad de código y, si todo pasa, generar un build de producción listo para desplegar."*

### 2. Automatización de Lanzamientos y Versionado
> *"Configura un flujo de **automatización de releases**. Necesito que cada vez que cree un 'tag' en Git, el sistema genere automáticamente una nota de lanzamiento (changelog), cree el binario o paquete correspondiente, lo suba a los lanzamientos de GitHub y notifique al equipo por Slack."*

### 3. Implementación de "Quality Gates" y Seguridad
> *"Añade pasos de seguridad a mi pipeline actual. Implementa **escaneos automáticos de vulnerabilidades** en las dependencias, verifica que no se hayan filtrado secretos en el código fuente mediante herramientas como Gitleaks y añade una aprobación manual necesaria antes de cualquier despliegue en el entorno de producción."*

### 4. Optimización de Tiempos de Build y Caching
> *"Mi pipeline de CI/CD está tardando más de 15 minutos. Analiza los pasos actuales y propón mejoras para **reducir el tiempo de ejecución**. Implementa estrategias de caché para las dependencias de `npm`, usa 'builds' incrementales y divide las pruebas en múltiples contenedores para ejecutarlas de forma concurrente."*

### 5. Gestión de Entornos y Despliegue Continuo
> *"Configura un flujo de **despliegue multietapa**. Los cambios deben desplegarse automáticamente en una URL de vista previa para cada 'Pull Request'. Una vez fusionado, debe ir al entorno de 'staging' para pruebas finales y, tras una validación exitosa, programar el despliegue en producción con una estrategia de rollback automático en caso de fallo."*

---

### 💡 Estrategias de un Experto en Automatización:
*   **Falla Rápido (Fail-Fast):** Coloca las pruebas más rápidas y críticas al principio del pipeline. Si algo va mal, es mejor saberlo en 30 segundos que en 10 minutos.
*   **Artefactos e Inmutabilidad:** Genera un artefacto de build una sola vez y pásalo a través de las diferentes etapas (test, staging, prod). Esto garantiza que lo que probaste sea exactamente lo que despliegas.
*   **Secretos Seguros:** Nunca expongas claves en los logs. Usa sistemas de gestión de secretos nativos (como GitHub Secrets) y asegúrate de que el pipeline solo tenga acceso a lo que necesita en cada etapa.
*   **Visibilidad y Notificaciones:** Un pipeline silencioso es peligroso. Configura notificaciones claras para éxitos y, sobre todo, para fallos, incluyendo enlaces directos a los logs de error para una resolución rápida.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Plataformas compatibles:** GitHub Actions (principal), GitLab CI, CircleCI, Jenkins, etc.
*   **Componentes del flujo:** Triggers, Jobs, Steps, Caching, Artifacts, Secrets y Quality Gates.
*   **Salida:** Archivos YAML de configuración de workflows, listas de secretos necesarios y estrategia de despliegue/rollback documentada.
