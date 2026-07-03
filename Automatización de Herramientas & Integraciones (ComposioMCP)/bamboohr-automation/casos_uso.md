# Casos de Uso: BambooHR Automation - Gestión de Recursos Humanos vía MCP

Esta skill permite automatizar las operaciones de recursos humanos en BambooHR utilizando el toolkit de Composio a través de Rube MCP. Facilita la gestión de empleados, solicitudes de tiempo libre (vacaciones), beneficios, dependientes y actualizaciones de perfiles, permitiendo crear flujos de trabajo de RRHH eficientes y sincronizados con otras plataformas empresariales.

### 1. Gestión y Búsqueda de Directorio de Empleados
> *"Utiliza la skill de **bamboohr-automation** para obtener el directorio completo de la empresa. Busca al empleado con el ID 123, extrae su departamento, puesto de trabajo y correo electrónico profesional, y verifica si su estado actual es 'Activo' antes de proceder con el envío de la documentación de bienvenida."*

### 2. Sincronización de Cambios Recientes
> *"Detecta todos los cambios en los perfiles de los empleados realizados **desde el lunes pasado**. Obtén los IDs de los empleados que han sido actualizados, insertados o eliminados, y extrae los nuevos detalles de su puesto o departamento para sincronizar automáticamente nuestra base de datos interna de nóminas."*

### 3. Gestión de Solicitudes de Tiempo Libre (Vacaciones)
> *"Gestiona una **solicitud de vacaciones**. Primero, verifica los tipos de tiempo libre disponibles (Vacaciones, Enfermedad, etc.). Comprueba que el empleado tiene saldo suficiente para una solicitud de 5 días en agosto y, si es así, crea la solicitud con las fechas correspondientes y añade una nota informativa para su responsable directo."*

### 4. Actualización Masiva de Perfiles de Empleado
> *"Actualiza la información de contacto de varios empleados. Cambia el 'Puesto de Trabajo' y el 'Departamento' para el ID 456 tras su promoción reciente. Asegúrate de verificar los valores actuales antes de realizar la actualización para mantener la integridad de los datos en el historial de cambios de BambooHR."*

### 5. Administración de Dependientes y Beneficios
> *"Obtén una lista de todos los dependientes asociados al empleado ID 789. Verifica los detalles de cobertura de beneficios para asegurar que el plan de salud esté correctamente asignado a sus dependientes legales, garantizando que el cumplimiento de la política de beneficios de la empresa sea del 100%."*

---

### 💡 Secretos de la Automatización con BambooHR:
*   **IDs Numéricos:** A diferencia de otras herramientas, los IDs de empleados en BambooHR son números enteros. Asegúrate de resolver siempre el nombre al ID correspondiente mediante el directorio antes de realizar operaciones de detalle o actualización.
*   **Formatos de Fecha ISO:** Para la detección de cambios (`since`), utiliza siempre el formato ISO 8601 (ej. `2024-01-15T00:00:00Z`). Para fechas de vacaciones, el formato estándar es `YYYY-MM-DD`.
*   **Permitir solo los Campos Necesarios:** Al solicitar detalles de un empleado, utiliza el parámetro `fields` para pedir solo los datos imprescindibles (ej. `firstName,lastName,jobTitle`). Esto acelera la respuesta y protege la privacidad de datos sensibles (PII).
*   **Acceso via Rube MCP:** Al integrar `https://rube.app/mcp` como servidor MCP, puedes conectar BambooHR mediante OAuth sin configurar APIs complejas. Verifica siempre que la conexión esté `ACTIVE` antes de iniciar flujos de escritura.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito** (requiere cuenta de BambooHR).
*   **Conectividad:** Rube MCP (`https://rube.app/mcp`) añadido como servidor.
*   **Autenticación:** OAuth mediante `RUBE_MANAGE_CONNECTIONS` con el toolkit `bamboohr`.
*   **Capacidades:** Directorio, Detalles de empleado, Detección de cambios, Gestión de tiempo libre, Beneficios y Dependientes.
*   **Enfoque:** Eficiencia en RRHH, cumplimiento de datos y automatización de procesos de personal.
