# Casos de Uso: Odoo Manufacturing Advisor - Gestión de Producción y MRP

Esta skill ofrece asesoramiento experto para configurar y optimizar el módulo de Fabricación de Odoo, cubriendo desde la estructuración de Listas de Materiales (BoM) hasta la ejecución y seguimiento de órdenes de producción.

### 1. Diseño de Listas de Materiales (BoM) Complejas
> *"Crea una **Lista de Materiales (BoM)** para un producto terminado con múltiples variantes. Define los componentes base, los componentes específicos de la variante y añade las operaciones de ruta necesarias (Molding, Assembly, Testing) con sus correspondientes Centros de Trabajo y tiempos de ejecución estimados."*

### 2. Configuración de Centros de Trabajo y Capacidad
> *"Configura un **Centro de Trabajo de alta capacidad** para una línea de ensamblaje. Establece la eficiencia de tiempo al 85% para considerar micro-paradas, define una capacidad de 2 operaciones simultáneas y asigna los costes por hora para obtener reportes precisos de rentabilidad por orden de fabricación."*

### 3. Ejecución y Planificación con MRP
> *"Ejecuta un **proceso de planificación MRP** para cubrir la demanda de ventas del próximo mes. Analiza los mensajes de reabastecimiento generados por Odoo e identifica qué Órdenes de Compra (PO) y Órdenes de Fabricación (MO) deben lanzarse de forma prioritaria para evitar cuellos de botella."*

### 4. Gestión de Kits y Subcontratación
> *"Diferencia entre un **BoM de tipo Kit** y uno de Fabricación Estándar. Crea un flujo de subcontratación donde envíes componentes a un proveedor externo y recibas el producto terminado, asegurando que el stock de los componentes se descuente correctamente del almacén del subcontratista."*

### 5. Control de Desperdicios y Órdenes de Scrap
> *"Gestiona las **pérdidas de material en producción**. Registra una Orden de Scrap para componentes defectuosos detectados durante el ensamblaje, asegurando que el inventario se ajuste sin romper la trazabilidad del lote y sin afectar negativamente a la planificación de materiales restante."*

---

### 💡 Secretos de la Fabricación en Odoo:
*   **BoM con Variantes:** Evita duplicar trabajo. Usa los atributos de producto den la BoM para definir qué componentes se consumen según la talla, color o configuración técnica, manteniendo una sola lista de materiales para cientos de variantes.
*   **Tiempos de Entrega (Lead Times):** El éxito del MRP depende de las fechas. Configura siempre el tiempo de entrega del proveedor y el tiempo de seguridad del almacén para que las compras se lancen con el margen suficiente para no detener la producción.
*   **Órdenes de Trabajo Activas:** Si necesitas medir la eficiencia real (OEE), debes activar las "Work Orders" en la configuración. Esto permite a los operarios marcar el inicio y fin de cada operación mediante una tablet o escáner, generando datos reales de productividad.
*   **Reserva de Componentes:** Configura la reserva de materiales como "Al confirmar la MO" para productos críticos. Esto asegura que el material esté bloqueado para esa orden y no sea consumido por otra de menor prioridad que se valide antes.

---

### ⚙️ Requisitos y Configuración
*   **Módulos:** Fabricación (MRP), Inventario. Opcional: Centros de Trabajo (Work Orders).
*   **Configuraciones:** Listas de Materiales, Rutas y Operaciones activadas.
*   **Versiones:** Odoo 15.0 en adelante (Enterprise permite flujos de Calidad y PLM integrados).
*   **Enfoque:** Producción industrial, planificación de recursos, control de costes y eficiencia operativa.
