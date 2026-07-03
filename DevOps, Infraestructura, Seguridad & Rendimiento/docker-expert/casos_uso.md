# Casos de Uso: Docker Expert

Esta skill te proporciona un experto avanzado en contenedores Docker con conocimiento profundo en construcción multi-etapa, optimización de imágenes, endurecimiento de seguridad (hardening), orquestación con Docker Compose y patrones de despliegue en producción. Ideal para transformar aplicaciones en microservicios eficientes, seguros y portables.

### 1. Optimización de Dockerfiles y Construcción Multi-Etapa
> *"Mi imagen de Docker ocupa más de 1.5GB y tarda mucho en compilarse. **Optimiza el Dockerfile** utilizando construcciones multi-etapa (multi-stage builds) para separar las dependencias de compilación del entorno de ejecución. Asegúrate de que las capas de caché estén bien ordenadas para que la instalación de paquetes de `npm` o `pip` no se repita innecesariamente."*

### 2. Endurecimiento de Seguridad (Container Hardening)
> *"Revisa la seguridad de mis contenedores. Asegúrate de que las imágenes no se ejecuten como el usuario **root**, crea usuarios específicos con UID/GID limitados, elimina cualquier secreto o clave de API de las capas de la imagen e impleméntalos mediante secretos de Docker o variables de entorno seguras en tiempo de ejecución."*

### 3. Orquestación con Docker Compose para Producción
> *"Configura un entorno de **Docker Compose listo para producción** que incluya mi aplicación de Next.js, una base de datos PostgreSQL y un servidor Redis. Implementa chequeos de salud (`healthchecks`) para asegurar que la app solo arranque cuando la base de datos esté lista, configura redes internas aisladas y define límites de recursos (CPU y memoria)."*

### 4. Reducción Radical del Tamaño de Imagen (Distroless/Alpine)
> *"Necesito que mi contenedor sea lo más pequeño posible para reducir la superficie de ataque y los tiempos de despliegue. Migra mi entorno de ejecución a **imágenes Distroless o Alpine**, elimina todas las herramientas de desarrollo adicionales y asegúrate de que solo los binarios necesarios para ejecutar la aplicación estén presentes en la imagen final."*

### 5. Configuración de Entornos de Desarrollo con Hot Reloading
> *"Ayúdame a configurar un **flujo de trabajo de desarrollo con contenedores**. Quiero que al cambiar el código en mi máquina local, la aplicación dentro del contenedor se actualice automáticamente (Hot Reloading) mediante montajes de volumen (`volumes`), y que pueda conectar un depurador (debugger) al puerto expuesto del contenedor."*

---

### 💡 Secretos del Experto en Docker:
*   **Capas Inteligentes:** Copia siempre los archivos de dependencias (`package.json`, `requirements.txt`) ANTES que el resto del código fuente. Esto permite que Docker reutilice la capa de instalación si tus dependencias no han cambiado, ahorrando minutos en cada build.
*   **Menos es Más:** Una imagen de producción no necesita `git`, `curl` (excepto para healthchecks), ni compiladores. Usa multi-stage para compilar en una imagen "pesada" y copiar solo los binarios a una imagen "ligera".
*   **Redes Aisladas:** En Docker Compose, crea redes separadas para el frontend y el backend. La base de datos nunca debería ser accesible desde la red pública del frontend; manténla en una red internal exclusiva para el backend.
*   **Healthchecks Reales:** Un contenedor "running" no significa que la app esté lista. Implementa healthchecks que verifiquen el estado real de la aplicación (ej. una ruta `/health` que devuelva 200) para que el orquestador sepa cuándo el tráfico es seguro.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Conceptos Clave:** Multi-stage build, .dockerignore, Layers, Docker Compose, Healthchecks, User Namespaces, Distroless/Alpine.
*   **Salida:** Dockerfiles optimizados, archivos docker-compose.yml coherentes, configuraciones de seguridad y estrategias de despliegue.
*   **Validación:** Uso de `docker build`, `docker history` y `docker-compose config` para asegurar la validez de las configuraciones.
