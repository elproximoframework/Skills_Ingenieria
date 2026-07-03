# Casos de Uso: 3D Web Experience

Esta skill te permite llevar la tercera dimensión a la web de forma profesional. Desde configuradores de productos interactivos hasta portafolios inmersivos, utilizamos Three.js, React Three Fiber y Spline para crear experiencias que sorprenden sin sacrificar el rendimiento.

### 1. Configurador de Productos 3D
> *"Crea un **configurador de zapatillas en 3D** utilizando React Three Fiber. El usuario debe poder rotar el modelo, hacer zoom y cambiar los colores de diferentes partes de la zapatilla en tiempo real. Incluye un estado de carga mientras se descarga el modelo GLB."*

### 2. Portafolio Inmersivo con Spline
> *"Diseña una sección de 'Hero' para mi portafolio que incluya una **escena interactiva de Spline**. Quiero que la escena responda al movimiento del ratón y que sea lo suficientemente ligera como para que no afecte a la velocidad de carga en dispositivos móviles."*

### 3. Experiencia Web con Animación al Scroll
> *"Implementa una **experiencia de scroll-driven 3D** donde una cámara viaje a través de un escenario 3D a medida que el usuario baja por la página. Utiliza GSAP para sincronizar el movimiento de la cámara con las secciones de texto de la web."*

### 4. Optimización de Modelos y WebGL
> *"Tengo un modelo 3D que pesa 20MB y hace que la web vaya lenta. Ayúdame a **optimizarlo reduciendo la cuenta de polígonos**, horneando (baking) las texturas y comprimiéndolo a formato GLB con Draco para que pese menos de 2MB."*

### 5. Integración de Escenas 3D en React
> *"Enséñame a integrar un modelo 3D en mi aplicación de React usando **React Three Fiber**. Necesito configurar las luces, las sombras y añadir controles de órbita para que el usuario pueda interactuar con el modelo de forma natural."*

---

### 💡 Consejos para el 3D en la web:
*   **Propósito Claro:** Solo usa 3D si aporta valor real (visualización de producto, interactividad necesaria). Si una imagen o un vídeo bastan, úsalos para ahorrar batería y tiempo de carga.
*   **Móvil Primero:** El 3D consume mucha batería y recursos. Prueba siempre en dispositivos móviles reales y considera desactivar efectos pesados o usar modelos de menor resolución para smartphones.
*   **Estado de Carga:** Los modelos 3D son archivos pesados. Muestra siempre un porcentaje de carga o una imagen de marcador de posición (placeholder) mientras la escena se inicializa para no frustrar al usuario.
*   **Formatos Eficientes:** Usa siempre el formato **GLB/GLTF**. Es el estándar de la web y el más optimizado para la transmisión de datos 3D.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Tecnologías:** Three.js, React Three Fiber (R3F), @react-three/drei, Spline, WebGL y GSAP.
*   **Pipeline de Activos:** Recomendamos el uso de Blender para el modelado y herramientas de compresión como `gltf-transform`.
*   **Rendimiento:** Objetivo de < 100K polígonos y archivos < 5MB para una experiencia web fluida.
