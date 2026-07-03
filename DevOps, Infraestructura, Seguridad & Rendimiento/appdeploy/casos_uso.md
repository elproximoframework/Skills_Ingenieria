# Casos de Uso: AppDeploy

Esta skill permite desplegar aplicaciones web completas (con backend, base de datos y almacenamiento) de forma instantánea y obtener una URL pública. Es ideal para publicar prototipos, aplicaciones en producción o actualizar sitios web existentes directamente desde tu entorno de desarrollo mediante comandos simples.

### 1. Despliegue de una Nueva Aplicación Web
> *"He terminado mi aplicación de **React con Vite**. Usa AppDeploy para publicarla y dame una URL pública. Configura el tipo de aplicación como `frontend-only` y usa la plantilla de `react-vite`. Una vez desplegada, confírmame el estado para asegurar que el build fue exitoso."*

### 2. Actualización de una Aplicación Existente
> *"He corregido un error en la interfaz de mi aplicación (ID: `app_123`). Usa `deploy_app` para **subir los cambios** a los archivos correspondientes. No olvides incluir un mensaje de intención como 'bugfix - corregido error en el menú de navegación' para el historial de versiones."*

### 3. Despliegue de App Fullstack (Frontend + Backend)
> *"Crea una aplicación de **Next.js con un backend de API**. Usa AppDeploy para configurar la infraestructura completa, incluyendo la base de datos y el almacenamiento de archivos. Proporcióname la URL pública de producción y verifica que los logs del servidor no muestren errores iniciales."*

### 4. Gestión de Versiones y Rollback
> *"Mi última actualización ha roto algo. Lista las **versiones disponibles** de mi aplicación mediante `get_app_versions`, busca la versión estable anterior y aplícala (`apply_app_version`) para restaurar el servicio inmediatamente."*

### 5. Auditoría y Lectura de Código en Despliegue
> *"Necesito verificar qué código hay actualmente en el servidor para el archivo `src/api/config.ts`. Usa `src_read` para leer el contenido del archivo directamente desde el snapshot activo de la aplicación y asegúrate de que las variables de entorno estén bien configuradas."*

---

### 💡 Secretos para un despliegue exitoso:
*   **Instrucciones Primero:** Antes de cualquier despliegue, llama siempre a `get_deploy_instructions`. Esto te dará las reglas y restricciones actuales de la plataforma, evitando fallos de build innecesarios.
*   **Plantillas Inteligentes:** Si tu app es nueva, define el `frontend_template` correcto (`html-static`, `react-vite` o `nextjs-static`). AppDeploy se encargará de incluir los archivos base del framework por ti.
*   **Mensajes de Intención Claros:** Usa el campo `intent` para documentar por qué estás desplegando. Esto facilita enormemente la gestión de versiones y saber cuándo se introdujo un cambio específico.
*   **Monitoreo Post-Despliegue:** No asumas que porque el comando terminó, la app funciona. Usa `get_app_status` para revisar el snapshot de QA y los logs de errores reales del frontend y backend en vivo.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Configuración Inicial:** Requiere una API Key que se obtiene mediante un simple `curl` (explicado en la documentación de la skill).
*   **Tipos de App:** Frontend-only o Frontend+Backend.
*   **Límites:** Soporta múltiples versiones, búsqueda en código fuente (`grep`), lectura de archivos y gestión completa del ciclo de vida de la aplicación.
