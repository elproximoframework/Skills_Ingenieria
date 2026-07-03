# Casos de Uso: Gmail Automation - Gestión Inteligente de Correo Electrónico

Esta skill permite interactuar con Gmail de forma ligera y potente sin necesidad de servidores MCP complejos. Utiliza scripts de Python para buscar correos, leer mensajes, enviar emails (incluyendo HTML y alias), gestionar borradores y organizar la bandeja de entrada mediante etiquetas (leído, archivado, destacado, etc.). Es ideal para automatizar comunicaciones y procesar información entrante de forma eficiente.

### 1. Búsqueda Avanzada y Limpieza de Bandeja de Entrada
> *"Utiliza la skill de **gmail-automation** para buscar todos los correos no leídos de 'jefe@empresa.com' recibidos en las últimas 24 horas. Marca como 'Destacados' aquellos que mencionen la palabra 'Urgente' en el asunto y archiva el resto de correos de boletines informativos (newsletters) que tengan más de un mes de antigüedad."*

### 2. Envío Automatizado de Emails y Reportes HTML
> *"Envía un **correo de actualización técnica** al equipo de desarrollo. Utiliza el formato HTML para incluir una tabla de resultados y una lista de tareas pendientes, envía copias (CC) al responsable de producto y asegúrate de que el remitente sea nuestro alias oficial de soporte 'Soporte Técnico <soporte@empresa.io>'."*

### 3. Gestión de Borradores para Revisión Humana
> *"Crea un **borrador de respuesta** para el cliente que solicitó el presupuesto. Redacta una respuesta profesional basada en los detalles del proyecto discutidos, incluye el asunto 'Presupuesto Proyecto v2' y guárdalo en la carpeta de borradores de Gmail para que yo pueda revisarlo y enviarlo manualmente más tarde."*

### 4. Automatización de Etiquetas y Organización
> *"Organiza los correos de facturación. Busca todos los mensajes que contengan la palabra 'Factura' o 'Invoice', añádeles la etiqueta de sistema 'IMPORTANTE' y la etiqueta de usuario 'Facturación 2024'. Si el correo tiene más de 7 días, elimínale la etiqueta de 'UNREAD' para mantener la bandeja de entrada despejada."*

### 5. Lectura y Extracción de Datos de Mensajes
> *"Obtén el **contenido completo** del correo con el ID especificado. Extrae el texto del mensaje para procesar las métricas de rendimiento mencionadas y genera un resumen ejecutivo. Si el mensaje contiene metadatos técnicos, extráelos por separado para facilitar su análisis en nuestra base de datos."*

---

### 💡 Secretos de la Automatización con Gmail:
*   **Sintaxis de Búsqueda de Gmail:** Aprovecha el potente motor de búsqueda de Gmail (ej. `after:2024/01/01`, `has:attachment`, `newer_than:7d`). Puedes combinar operadores con `OR` y `-` (NOT) para realizar filtrados extremadamente precisos.
*   **Configuración de Alias:** Puedes enviar correos desde cualquier alias que tengas configurado en la configuración de Gmail. Esto es perfecto para automatizaciones que necesitan representar a diferentes departamentos o marcas.
*   **Gestión Segura de Tokens:** Los tokens de acceso se guardan de forma segura en el llavero del sistema operativo (Keychain en macOS, Windows Credential Locker en Windows). No necesitas gestionar archivos `.json` de credenciales manualmente.
*   **Límites de Google Workspace:** Esta herramienta está optimizada para cuentas de Google Workspace. Asegúrate de cumplir con las cuotas de envío de Google para evitar bloqueos temporales por spam.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** Requiere una **cuenta de Google Workspace** (las cuentas de Gmail personales `.gmail.com` no son compatibles).
*   **Instalación:** Necesitas ejecutar `python scripts/auth.py login` la primera vez para autenticarte mediante OAuth en tu navegador.
*   **Seguridad:** Los tokens se refrescan automáticamente cuando expiran.
*   **Versatilidad:** Soporta texto plano y HTML, CC/BCC, y gestión completa de etiquetas del sistema.
