# Casos de Uso: Building Native UI (Expo)

Esta skill es la guía definitiva para construir aplicaciones móviles hermosas y fluidas con **Expo Router**. Cubre desde los fundamentos de navegación y estilo hasta animaciones avanzadas y patrones nativos siguiendo las **Apple Human Interface Guidelines**.

### 1. Creación de Navegación Nativa con Pestañas (Native Tabs)
> *"Diseña la estructura de navegación para mi aplicación utilizando **NativeTabs**. Necesito dos pestañas: 'Inicio' y 'Buscar'. Configura los iconos usando **SF Symbols** y asegúrate de que cada pestaña tenga su propio stack de navegación independiente."*

### 2. Implementación de Vistas de Detalle con Animación de Zoom
> *"Crea una vista de detalle para un producto. Utiliza `Link.AppleZoom` para crear una **transición de zoom fluida** (estilo iOS 18) de la tarjeta del producto a la pantalla completa. Asegúrate de que el fondo utilice un efecto de desenfoque (`expo-blur`)."*

### 3. Formularios Dinámicos con Form Sheets
> *"Implementa un formulario de 'Nuevo Comentario' que aparezca como una **formSheet** de iOS. Configura los 'detents' para que pueda abrirse a media pantalla (0.5) o pantalla completa (1.0) y añade un botón de envío en el header."*

### 4. Búsqueda Integrada en el Header
> *"Añade una **barra de búsqueda nativa** al header de mi lista de productos utilizando `headerSearchBarOptions`. Implementa la lógica para filtrar los elementos de la lista en tiempo real a medida que el usuario escribe."*

### 5. Menús Contextuales y Vistas Previas (Haptic-Touch)
> *"Mejora la experiencia de usuario añadiendo **menús contextuales** a los elementos de mi lista. El usuario debe poder mantener pulsado un elemento para ver opciones como 'Compartir', 'Editar' o 'Eliminar' con iconos de SF Symbols y respuesta háptica."*

---

### 💡 Reglas de oro para aplicaciones nativas:
*   **Expo Go Primero:** Siempre intenta ejecutar tu app en Expo Go antes de crear builds personalizados. La mayoría de las librerías modernas funcionan sin necesidad de código nativo propio.
*   **ScrollViews Inteligentes:** Envuelve siempre tu componente raíz en un `ScrollView` con `contentInsetAdjustmentBehavior="automatic"`. Esto gestiona automáticamente las áreas seguras (safe areas) de forma elegante.
*   **Iconos Nativos:** Usa `expo-image` con `source="sf:name"` para utilizar los iconos oficiales de Apple (SF Symbols) directamente, logrando una integración perfecta con el sistema.
*   **Estilo Manzana:** Sigue siempre las guías de diseño de Apple. Usa `borderCurve: 'continuous'` para las esquinas redondeadas y prefiere `flex gap` sobre márgenes para un espaciado más limpio.
*   **Interactividad Háptica:** Usa `expo-haptics` para proporcionar respuestas táctiles en acciones importantes, haciendo que la app se sienta más "viva" y premium.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Tecnologías:** Expo Router, React Native, Reanimated, SF Symbols, Expo Image y Expo Blur.
*   **Estándares:** Estricto cumplimiento de **Apple Human Interface Guidelines**.
*   **Referencia:** Consulta los archivos en `./references/` para patrones específicos de animaciones, formularios, almacenamiento y visual effects.
