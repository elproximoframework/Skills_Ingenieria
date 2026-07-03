# Casos de Uso: Production Scheduling - Optimización de la Programación de Producción

Esta skill proporciona conocimiento experto para planificar operaciones de fabricación, secuenciar trabajos para minimizar tiempos de cambio, equilibrar líneas de producción y resolver cuellos de botella en entornos industriales.

### 1. Secuenciación de Trabajos y Minimización de Setup
> *"Optimiza la **secuenciación de 15 órdenes de producción** en una línea de pintura. Aplica una secuencia de 'claro a oscuro' para minimizar el tiempo de limpieza de las boquillas y agrupa los trabajos por tamaño para reducir los ajustes de los transportadores, calculando el ahorro total en tiempo de inactividad."*

### 2. Gestión de Cuellos de Botella (Teoría de Restricciones)
> *"Identifica el **recurso restrictivo (drum)** en una planta de ensamblaje de 5 estaciones midiendo la carga vs. capacidad. Implementa una estrategia de 'Drum-Buffer-Rope' para asegurar que la estación de soldadura técnica nunca se detenga por falta de material procedentes de las estaciones previas (starvation)."*

### 3. Respuesta ante Disrupciones en Tiempo Real
> *"Re-planifica la producción tras una **avería crítica en la máquina CNC principal**. Evalúa qué órdenes de entrega urgente se ven afectadas, propone una ruta alternativa para las piezas críticas utilizando máquinas menos eficientes y ajusta el calendario de entregas comunicando proactivamente el nuevo ETA a ventas."*

### 4. Nivelado de Carga y Heijunka
> *"Implementa un **nivelado de producción (Heijunka)** para una familia de productos con demanda variable. Diseña una secuencia repetitiva (e.g., A-B-A-C en lugar de AAA-BB-C) para suavizar el consumo de componentes en el almacén y evitar picos de trabajo inmanejables al final del turno."*

### 5. Optimización de Cambios de Formato (SMED)
> *"Analiza un proceso de **cambio de molde que dura 60 minutos**. Clasifica las tareas entre 'internas' (máquina parada) y 'externas' (máquina en marcha), y diseña un plan de mejora SMED para reducir el tiempo de parada a menos de 15 minutos mediante el pre-montaje de herramientas y estandarización de anclajes."*

---

### 💡 Secretos de la Programación de Producción:
*   **Capacidad Finita vs. Infinita:** No confíes ciegamente en el calendario del MRP. Casi todos los MRP asumen capacidad infinita. Usa herramientas de programación de capacidad finita (FCS) para ver cuándo una máquina está realmente sobrecargada y mover los trabajos manualmente.
*   **Protege la Restricción:** Un minuto perdido en el cuello de botella es un minuto perdido para toda la fábrica. Prioriza siempre el mantenimiento preventivo y la asignación de los mejores operarios a la máquina más lenta del proceso.
*   **Buffer de Tiempo:** No uses solo buffers de inventario. Usa buffers de tiempo (holgura programada) antes del cuello de botella para absorber pequeñas variaciones de las máquinas anteriores sin detener el ritmo de la fábrica.
*   **Adherencia al Plan:** Mide cuántos trabajos empiezan y terminan exactamente cuando se programaron. Una adherencia baja indica que los estándares de tiempo (tiempos de ciclo o setup) son irreales o que la comunicación con el suelo de fábrica está fallando.

---

### ⚙️ Requisitos y Configuración
*   **Metodologías:** TOC (Theory of Constraints), SMED, JIT, Heijunka, DBR.
*   **Sistemas:** ERP (SAP, Oracle, Odoo), MES (Sistemas de Ejecución de Manufactura), Herramientas de APS.
*   **KPIs:** OEE (Efectividad Total del Equipo), Lead Time de fabricación, WIP (Trabajo en Curso).
*   **Enfoque:** Productividad máxima, cumplimiento de plazos de entrega y reducción de costes operativos por cambio.
