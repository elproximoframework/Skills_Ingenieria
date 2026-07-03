# Casos de Uso: Next.js Best Practices

Esta skill proporciona los principios fundamentales para el desarrollo con el **App Router de Next.js**. Aprende a decidir entre Server y Client Components, diseñar estrategias de fetching de datos eficientes, optimizar el rendimiento mediante la gestión de imágenes y caché, y evitar anti-patrones comunes.

### 1. Decisión de Arquitectura: Server vs Client Components
> *"Ayúdame a decidir qué partes de mi página de 'Perfil de Usuario' deben ser **Server Components** y cuáles **Client Components**. La página muestra datos del usuario de la base de datos pero también tiene un botón para editar el nombre y un toggle de notificaciones."*

### 2. Optimización de Imágenes y Core Web Vitals
> *"Mi página principal tiene un **puntuación de LCP baja**. Revisa cómo estoy usando el componente `next/image`. Asegúrate de que las imágenes por encima del pliegue (above-the-fold) tengan prioridad, que el tamaño sea responsivo y que haya un marcador de posición (blur placeholder) para evitar saltos de diseño (CLS)."*

### 3. Implementación de Metadata Dinámica para SEO
> *"Necesito configurar el **SEO** para una tienda online. Crea una función `generateMetadata` que lea el título y la descripción del producto de la base de datos según la URL actual, y añade las etiquetas de Open Graph para que los productos se vean bien al compartirlos en redes sociales."*

### 4. Estrategia de Caché y Revalidación de Datos
> *"Diseña una estrategia de caché para un blog. Quiero que los artículos se sirvan de forma estática para máxima velocidad, pero que si edito un post en el CMS, la caché se limpie automáticamente usando **revalidación bajo demanda (`revalidatePath`)**."*

### 5. Gestión de Errores y Carga Declarativa
> *"Configura los archivos **`loading.tsx` y `error.tsx`** para mi sección de 'Dashboard'. Quiero ver un esqueleto de carga mientras se obtienen los datos financieros y que, si la API falla, el usuario vea un mensaje de error amigable con un botón para reintentar, sin que se rompa el resto de la aplicación."*

---

### 💡 Reglas de oro de Next.js Best Practices:
*   **Servidor por Defecto:** Empieza siempre con Server Components. Solo 'baja' a Client Components cuando necesites interactividad (hooks, eventos). Esto reduce drásticamente el tamaño del JavaScript que se envía al navegador.
*   **Fetch donde se necesita:** No pases datos por muchas capas de componentes. Haz el `fetch` directamente en el componente que lo necesita; Next.js gestiona la duplicación de peticiones por ti.
*   **Validación con Zod:** Valida siempre los datos que recibes en tus **Route Handlers** (API) y **Server Actions** utilizando Zod para asegurar la integridad de la base de datos y evitar errores en runtime.
*   **Divide y Vencerás:** Usa **Dynamic Imports** para cargar componentes pesados (como gráficos o editores de texto) solo cuando sean necesarios, mejorando el tiempo de interacción inicial de la página.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Áreas de conocimiento:** Server Components, Client Components, Data Fetching, Routing, API Routes, Caching, Metadata y SEO.
*   **Compatibilidad:** Next.js 13.4+ (App Router).
*   **Enfoque:** Rendimiento, escalabilidad y mejores prácticas de ingeniería web.
