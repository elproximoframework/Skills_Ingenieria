# Casos de Uso: Bash Defensive Patterns

Esta skill te enseña a escribir scripts de Bash de grado de producción utilizando técnicas de programación defensiva. Se enfoca en la robustez, el manejo de errores y la seguridad para automatizaciones, pipelines de CI/CD y utilidades del sistema, evitando los fallos comunes que pueden causar desastres en entornos reales.

### 1. Creación de Scripts de Automatización Robustos
> *"Necesito escribir un script de Bash para **limpiar logs antiguos** y rotar archivos en mi servidor. Usa patrones defensivos para asegurar que el script no borre nada por error si una variable está vacía, que maneje correctamente los espacios en los nombres de archivos y que termine con un error claro si el disco está lleno."*

### 2. Desarrollo de Pipelines de CI/CD Seguros
> *"Ayúdame a crear un script para mi **pipeline de despliegue en GitHub Actions**. Implementa el 'Strict Mode' (`set -euo pipefail`), valida que todas las variables de entorno necesarias estén presentes antes de ejecutar y añade 'traps' para limpiar archivos temporales si el script falla a mitad de camino."*

### 3. Utilidades de Administración de Sistemas con Registro (Logging)
> *"Crea una utilidad de línea de comandos para **gestionar copias de seguridad**. El script debe incluir un sistema de logging detallado, validar los permisos de usuario (para no ejecutarse como root si no es necesario) y permitir un modo 'dry-run' para previsualizar las acciones sin ejecutarlas realmente."*

### 4. Scripts Multiplataforma y Manejo de Errores Críticos
> *"Escribe un script que deba funcionar tanto en **Linux como en macOS**. Usa técnicas defensivas para detectar las diferencias entre herramientas como `sed` o `awk` en ambos sistemas, maneja los estados de salida de cada comando y asegúrate de que fallar en una tubería (pipe) detenga el script inmediatamente."*

---

### 💡 Reglas de Oro para un Bash Defensivo:
*   **Strict Mode:** Empieza siempre con `set -euo pipefail`. Esto hace que el script falle inmediatamente si un comando falla, si usas una variable no definida o si un comando en una tubería falla.
*   **Comillas Siempre:** Envuelve todas las variables en comillas dobles (`"$VARIABLE"`) para evitar que el shell interprete espacios o caracteres especiales como separadores.
*   **Validación de Entradas:** Nunca asumas que el usuario o el sistema han proporcionado los datos correctos. Verifica la existencia de archivos, directorios y variables antes de operar con ellos.
*   **Limpieza Automática (Traps):** Usa el comando `trap` para ejecutar funciones de limpieza (como borrar archivos temporales) automáticamente cuando el script termine, ya sea con éxito o por un error inesperado.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Entorno:** Bash (v3+, v4+ preferido), compatible con entornos Linux y macOS.
*   **Enfoque:** Programación defensiva, manejo de señales, validación de inputs y logging estructurado.
*   **Resultado:** Scripts que fallan de forma grácil y segura, protegiendo la integridad del sistema y facilitando la depuración.
