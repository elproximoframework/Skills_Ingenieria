# Casos de Uso: Google Drive Automation - Gestión Inteligente de Archivos en la Nube

Esta skill permite automatizar la gestión de archivos y carpetas en Google Drive de forma ligera y eficiente. Utiliza scripts de Python para buscar archivos (búsqueda de texto completo o por título), listar contenidos de carpetas, subir y descargar archivos, crear estructuras de directorios, mover, copiar, renombrar y enviar archivos a la papelera. Es la herramienta ideal para organizar activos de proyectos y automatizar flujos de datos documentales.

### 1. Organización y Búsqueda de Activos de Proyecto
> *"Utiliza la skill de **google-drive-automation** para localizar todos los archivos que mencionen 'reporte trimestral'. Busca específicamente aquellos que tengan 'presupuesto' en el título, identifica sus IDs y muévelos a la carpeta de 'Documentos de Proyecto' que acabamos de crear para centralizar la información."*

### 2. Automatización de Cargas (Upload) y Respaldos
> *"Sube el archivo de reporte generado en mi máquina local (`~/Documents/final_report.pdf`) a la carpeta raíz de Google Drive. Renómbralo automáticamente como 'Reporte Q4 Final.pdf' y asegúrate de que se guarde específicamente en la carpeta con el ID del proyecto actual para que el resto del equipo tenga acceso inmediato."*

### 3. Gestión de Estructuras de Carpetas y Permisos
> *"Crea una **nueva estructura de carpetas** para el cliente. Crea una carpeta principal con el nombre del cliente y, dentro de ella, crea subcarpetas para 'Adjuntos', 'Contratos' y 'Entregables'. Una vez creadas, lista el contenido para verificar que la jerarquía es correcta y comparte el URL de la carpeta raíz."*

### 4. Descarga Masiva y Procesamiento Local
> *"Descarga los archivos de diseño compartidos conmigo. Localiza la carpeta mediante su URL de Google Drive, lista todos los archivos que contiene y descarga los archivos con formato PDF a mi carpeta local de `/downloads/` para proceder con su revisión técnica offline."*

### 5. Mantenimiento y Limpieza de Drive
> *"Realiza una **limpieza de archivos obsoletos**. Busca todos los archivos que contengan la palabra 'Borrador' o 'Draft', crea una copia de seguridad de los más importantes en una carpeta de archivo y envía el resto a la papelera de Google Drive para liberar espacio y mantener el orden del espacio de trabajo."*

---

### 💡 Secretos de la Automatización con Google Drive:
*   **Búsqueda por URL:** Puedes pegar directamente un enlace de Google Drive en los comandos de búsqueda y la herramienta extraerá automáticamente el ID del archivo o carpeta para realizar la operación. Esto ahorra tiempo de copiar y pegar IDs largos.
*   **Búsqueda Nativa Potente:** Además de búsquedas simples, puedes usar la sintaxis nativa de Drive (ej. `mimeType='application/pdf'`) para filtrar archivos por tipo de contenido, fecha de modificación o propietario.
*   **Gestión de IDs:** Google Drive utiliza identificadores largos y complejos. Obtén estos IDs mediante los comandos `list`, `search` o `find-folder` antes de realizar operaciones de movimiento, copia o renombrado.
*   **Seguridad con Keyring:** Al igual que con Gmail, los tokens de acceso se guardan de forma segura en el gestor de credenciales de tu sistema operativo, eliminando la necesidad de archivos de secretos expuestos en el disco.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** Requiere una **cuenta de Google Workspace** (las cuentas de Gmail personales `.gmail.com` no son compatibles).
*   **Integración:** Acceso total de lectura y escritura sin necesidad de un servidor MCP externo.
*   **Instalación:** Requiere una autenticación inicial mediante `python scripts/auth.py login` en el navegador.
*   **Limitación importante:** Esta herramienta no descarga directamente Google Docs, Sheets o Slides (estos deben exportarse primero desde la web o mediante herramientas dedicadas).
