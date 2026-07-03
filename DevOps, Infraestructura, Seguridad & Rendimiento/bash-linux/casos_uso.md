# Casos de Uso: Bash Linux Patterns

Domina los patrones esenciales del terminal Bash para sistemas Linux y macOS. Esta skill cubre desde comandos fundamentales y tuberías (pipes) hasta gestión de procesos, procesamiento de texto avanzado y plantillas de scripts seguros para automatización y administración de sistemas.

### 1. Operaciones de Archivos y Búsqueda Avanzada
> *"Necesito encontrar todos los archivos `.js` en mi proyecto que contengan la palabra 'TODO', listar sus nombres y el tamaño que ocupan en disco. Usa una **combinación de tuberías (`|`)** con `find`, `grep` y `du` para darme un resumen rápido."*

### 2. Gestión de Procesos y Puertos
> *"Mi servidor está fallando porque el **puerto 3000 ya está en uso**. Ayúdame a identificar qué proceso está utilizando ese puerto (`lsof`), muestra los detalles del proceso y, si es necesario, dame la orden para finalizarlo (`kill`) de forma segura."*

### 3. Procesamiento de Texto con Sed, Awk y Grep
> *"Tengo un archivo CSV con miles de líneas. Necesito extraer la primera columna (`awk`), ordenarla alfabéticamente (`sort`), eliminar los duplicados (`uniq`) y contar cuántos elementos únicos hay (`wc`). Además, reemplaza todas las instancias de '2023' por '2024' en el archivo original usando `sed`."*

### 4. Automatización con Scripts Seguros
> *"Ayúdame a crear un script de Bash para **automatizar mi despliegue**. El script debe incluir el 'Strict Mode' para fallar ante errores, usar colores para informar del progreso, validar si herramientas como `git` o `docker` están instaladas antes de empezar y manejar variables de entorno de forma segura."*

### 5. Interacción con APIs mediante Curl
> *"Realiza una petición POST a mi API local para crear un nuevo usuario. Debes **enviar un JSON** con el nombre y el correo electrónico, incluir los encabezados de `Content-Type` adecuados y guardar la respuesta del servidor en un archivo llamado `response.json`."*

---

### 💡 Patrones de Poder en Bash:
*   **Encadenamiento con `&&`:** Úsalo para asegurarte de que un comando solo se ejecute si el anterior tuvo éxito (ej. `npm install && npm run build`).
*   **Set -euo pipefail:** Es el "Botón de Seguridad". Evita que tus scripts sigan ejecutándose cuando algo sale mal, ahorrando horas de depuración por fallos silenciosos.
*   **Comillas Dobles Siempre:** En Bash, el texto es el rey. Envuelve siempre tus variables en comillas `"$VAR"` para evitar que los espacios o globos de texto rompan tu lógica.
*   **Trap para Limpieza:** Usa `trap cleanup EXIT` para asegurar que tus scripts siempre dejen el sistema limpio, borrando archivos temporales incluso si el usuario cancela la ejecución con `Ctrl+C`.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Sistemas:** Linux (Ubuntu, Debian, CentOS, etc.) y macOS (zsh compatible).
*   **Nivel:** Desde principiante (comandos base) hasta avanzado (scripting defensivo).
*   **Uso:** Ideal para administración de servidores, DevOps, automatización de tareas locales y desarrollo de software en entornos Unix.
