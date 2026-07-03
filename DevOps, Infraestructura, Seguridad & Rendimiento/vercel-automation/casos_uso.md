# Casos de Uso: Vercel Automation

Esta skill permite automatizar todas las operaciones de la plataforma Vercel a través de Rube MCP (Composio). Puedes gestionar despliegues, dominios, registros DNS, variables de entorno, proyectos y equipos directamente mediante comandos, lo que facilita enormemente la integración de Vercel en tus flujos de trabajo de automatización y CI/CD.

### 1. Monitoreo e Inspección de Despliegues y Logs
> *"Lista mis últimos **despliegues en Vercel** para el proyecto 'mi-web-app'. Filtra solo aquellos que tengan estado `ERROR`. Para el despliegue más reciente con fallos, obtén los logs de construcción (`VERCEL_GET_DEPLOYMENT_LOGS`) para identificar por qué falló el build y revisa los logs de ejecución (`VERCEL_GET_RUNTIME_LOGS`) para ver si hay errores en las Serverless Functions."*

### 2. Gestión de Variables de Entorno por Entorno
> *"Necesito actualizar la clave de la API de producción. Lista las **variables de entorno** actuales de mi proyecto, añade una nueva variable llamada `API_SECRET` con el valor proporcionado, asegúrate de que solo esté disponible en el entorno de `production` y sea de tipo `sensitive`. Finalmente, confirma que la variable se ha añadido correctamente."*

### 3. Configuración de Dominios y Registros DNS
> *"Ayúdame a configurar el dominio `midominio.com` en Vercel. Verifica el estado del dominio y su configuración actual de DNS. Añade un **registro DNS de tipo A** que apunte a la IP de mi servidor de archivos y un registro TXT para la verificación de Google Search Console. Asegúrate de que los cambios se propaguen correctamente."*

### 4. Creación de Despliegues Automáticos desde Git
> *"Dispara un nuevo **despliegue de producción** para mi proyecto. Usa la rama `main` de mi repositorio de GitHub como fuente. Una vez iniciado, monitorea el progreso del despliegue y avísame cuando el estado cambie a `READY` y la URL pública esté disponible."*

### 5. Administración de Equipos y Permisos
> *"Lista todos los **equipos a los que pertenezco** en Vercel. Para el equipo 'Desarrollo Frontend', obtén la lista completa de miembros y sus roles (OWNER, MEMBER, DEVELOPER). Necesito verificar quién tiene permisos de administración para crear nuevos proyectos."*

---

### 💡 Secretos de la Automatización con Vercel:
*   **Conexión Rube MCP:** Esta skill utiliza Composio. Asegúrate de que la conexión a `vercel` esté activa ejecutando `RUBE_MANAGE_CONNECTIONS`. No necesitas configurar APIs manualmente, solo seguir el enlace de OAuth.
*   **IDs sobre Nombres:** Muchas herramientas aceptan tanto el nombre como el ID del proyecto. Sin embargo, para operaciones críticas como borrar variables de entorno, usar el ID obtenido mediante `VERCEL_LIST_PROJECTS` es mucho más seguro y evita ambigüedades.
*   **Redespliegue Necesario:** Recuerda que cambiar una variable de entorno no afecta a los despliegues que ya están activos. Siempre debes disparar un nuevo despliegue (`VERCEL_CREATE_NEW_DEPLOYMENT`) para que los cambios en la configuración surtan efecto.
*   **Logs Separados:** Vercel separa los logs de construcción (build) de los logs de tiempo de ejecución (runtime/functions). Si tu app no carga, revisa los de runtime; si ni siquiera llega a publicarse, revisa los de build.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito** (requiere cuenta en Vercel).
*   **Integración:** Rube MCP (Composio toolkit `vercel`).
*   **Capacidades:** Gestión de despliegues, dominios, DNS, env vars, proyectos y equipos.
*   **Seguridad:** Las variables de tipo 'secret' o 'sensitive' son de solo escritura; sus valores no se pueden recuperar una vez creados, garantizando la máxima privacidad.
