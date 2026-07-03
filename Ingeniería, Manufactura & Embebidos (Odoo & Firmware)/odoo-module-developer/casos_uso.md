# Casos de Uso: Odoo Module Developer - Desarrollo de Extensiones Personalizadas

Esta skill guía a los desarrolladores en la creación de módulos robustos y escalables para Odoo, siguiendo las mejores prácticas de arquitectura, herencia de modelos y estándares de codificación del ecosistema Odoo.

### 1. Creación de Estructura de Módulos (Scaffolding)
> *"Genera la **estructura completa de un nuevo módulo** llamado `fleet_custom_extension`. Crea el archivo `__manifest__.py` con las dependencias necesarias de `fleet`, define la carpeta de modelos, vistas y seguridad, e incluye los archivos `__init__.py` correspondientes para que el módulo sea instalable."*

### 2. Herencia y Extensión de Modelos Existentes
> *"Extiende el modelo de **Contactos (`res.partner`)** para añadir campos personalizados de 'Nivel de Fidelidad' y 'Fecha de Última Auditoría'. Asegúrate de utilizar la herencia lógica (`_inherit`) para no modificar el núcleo de Odoo y que los nuevos campos sean visibles en el formulario de contactos mediante una vista heredada."*

### 3. Implementación de Lógica de Negocio (ORM)
> *"Escribe una función de **campo computado (`compute`)** que calcule el margen de beneficio de una Orden de Venta en tiempo real. Implementa decoradores `@api.depends` para asegurar que el valor se actualice cada vez que cambie el precio unitario o la cantidad de las líneas, permitiendo que el campo sea almacenable para realizar búsquedas rápido."*

### 4. Gestión de Seguridad y Reglas de Acceso
> *"Configura el archivo **`ir.model.access.csv`** para un nuevo modelo de 'Gestión de Activos'. Define permisos diferenciados para los grupos de 'Usuario' (solo lectura y creación) y 'Administrador' (permisos totales), y crea una Regla de Registro (`ir.rule`) para que los usuarios normales solo vean los activos de su propia sucursal."*

### 5. Funcionalidad de Mensajería y Chatter
> *"Integra el **sistema de Chatter de Odoo** en un modelo personalizado. Añade la herencia de `mail.thread` y `mail.activity.mixin`, y configura los campos necesarios para que los usuarios puedan enviar mensajes internos, adjuntar archivos y ver el historial de cambios (log) directamente en el formulario del registro."*

---

### 💡 Secretos del Desarrollo en Odoo:
*   **Namespace en Modelos:** Utiliza siempre un prefijo único en tus modelos (e.g., `hospital.patient` en lugar de solo `patient`) para evitar colisiones con otros módulos de la comunidad o futuras actualizaciones de Odoo.
*   **Clean Code Python:** Odoo utiliza patrones específicos. Por ejemplo, evita usar bucles `for` sobre conjuntos de registros si puedes realizar la operación mediante métodos del ORM como `filtered()` o `mapped()`, que son mucho más eficientes.
*   **Manejo de Versiones:** Sigue el estándar de versionado `{Odoo_version}.{Major}.{Minor}.{Patch}` (e.g., `17.0.1.0.0`). Esto facilita la gestión de migraciones y la identificación rápida de para qué versión base fue diseñado el módulo.
*   **Vistas Heredadas:** Al modificar vistas de Odoo, utiliza selectores de XPath precisos pero flexibles (`position="after"`, `position="inside"`). Evita reemplazar vistas completas, ya que esto romperá otros módulos que también intenten extender la misma pantalla.

---

### ⚙️ Requisitos y Configuración
*   **Lenguaje:** Python 3.8+, XML para vistas.
*   **Framework:** Odoo ORM (Versiones 14.0 a 17.0+).
*   **Herramientas:** VS Code con plugins de Odoo/Python, PostgreSQL para la base de datos.
*   **Enfoque:** Arquitectura modular, extensibilidad, seguridad de datos y optimización de base de datos.
