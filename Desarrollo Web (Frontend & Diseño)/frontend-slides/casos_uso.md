# Casos de Uso: Frontend Slides

Esta skill permite crear presentaciones HTML impresionantes, ricas en animaciones y totalmente independientes, ya sea desde cero o convirtiendo archivos PowerPoint existentes. El resultado es un único archivo HTML con todo el CSS y JS embebido, optimizado para ajustarse perfectamente al viewport sin necesidad de scroll.

### 1. Creación de un Pitch Deck desde Cero
> *"Necesito crear un **pitch deck para una startup de IA**. Quiero un diseño innovador y audaz (Excited/Energized). Ayúdame a estructurar las 10 diapositivas, incluyendo una cuadrícula de características, una diapositiva de citas y una de cierre con mis datos de contacto. Asegúrate de que tenga animaciones de entrada escalonadas."*

### 2. Conversión de PowerPoint a Web (HTML)
> *"Tengo una presentación `.pptx` corporativa muy aburrida. Ayúdame a **convertirla en una presentación HTML moderna**. Extrae el contenido y las imágenes del archivo original y aplícale un estilo elegante y profesional (Impressed/Confident) con tipografía distintiva y fondos degradados."*

### 3. Presentaciones Educativas con Edición en Vivo
> *"Crea una presentación para un **tutorial de JavaScript**. Necesito que incluya diapositivas de código con resaltado de sintaxis y que active la **edición en línea**. Quiero poder corregir el texto directamente en el navegador durante la clase y que los cambios se guarden automáticamente."*

### 4. Diseño Inmersivo sin Imágenes (Solo CSS)
> *"Diseña una presentación de 5 diapositivas sobre 'Arquitectura Minimalista'. No tengo imágenes, así que quiero que uses **gráficos generados con puro CSS**, degradados complejos, patrones geométricos y una tipografía serif muy elegante para crear una atmósfera calmada y enfocada."*

### 5. Optimización de Presentaciones para Cualquier Dispositivo
> *"Revisa mi presentación HTML actual. Asegúrate de que cumpla con las **reglas de ajuste al viewport (100vh)**: usa `clamp()` para todas las fuentes, restringe la altura de las imágenes y divide las diapositivas que tengan demasiado contenido para asegurar que nada se desborde y no aparezca scroll."*

---

### 💡 Reglas de oro para Frontend Slides:
*   **Sin Dependencias:** Las presentaciones son archivos HTML únicos. Nada de npm, nada de librerías externas pesadas. Todo se incluye en el archivo para que sea fácil de compartir y abrir en cualquier sitio.
*   **No al Scroll:** Cada diapositiva DEBE caber exactamente en la pantalla. Si el contenido se desborda, divídelo en dos diapositivas. Usa fuentes fluidas con `clamp()`.
*   **Estética "No-AI":** Evita los diseños genéricos. Usa tipografías únicas (Google Fonts/Fontshare), paletas de colores vibrantes con acentos nítidos y fondos con profundidad (degradados, patrones).
*   **Animaciones de Impacto:** En lugar de micro-interacciones dispersas, busca momentos de alto impacto: una carga de página bien orquestada con revelaciones escalonadas crea una impresión mucho más profesional.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Formatos:** Genera HTML/CSS/JS puro de una sola pieza.
*   **Conversión:** Capacidad para extraer contenido de archivos `.pptx` (requiere `python-pptx`).
*   **Interactividad:** Soporta edición de texto en el navegador, guardado en `localStorage` y exportación de archivos.
