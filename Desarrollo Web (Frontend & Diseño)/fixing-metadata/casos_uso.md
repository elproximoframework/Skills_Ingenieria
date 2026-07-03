# Casos de Uso: Fixing Metadata (SEO & Social Share)

Esta skill está diseñada para auditar y corregir los metadatos HTML de tu sitio web. Asegura que tus páginas tengan títulos y descripciones optimizadas para SEO, URLs canónicas correctas, etiquetas de Open Graph para redes sociales, favicons funcionales y datos estructurados (JSON-LD) válidos.

### 1. Auditoría y Corrección de Metadatos Críticos
> *"Revisa los metadatos de mi página de inicio. Asegúrate de que no haya **etiquetas duplicadas** (títulos o descripciones), que el título siga un formato consistente y que la descripción sea texto plano sin caracteres extraños, optimizada para buscadores."*

### 2. Optimización de Previsualización en Redes Sociales (Open Graph)
> *"Mis enlaces no se ven bien al compartirlos en **WhatsApp o Twitter**. Configura las etiquetas de Open Graph (`og:title`, `og:description`, `og:image`) y Twitter Cards. Asegúrate de que las imágenes usen URLs absolutas y que `og:url` coincida exactamente con la URL canónica."*

### 3. Gestión de URLs Canónicas e Indexación
> *"Tengo varias versiones de la misma página y Google me está penalizando por **contenido duplicado**. Configura la etiqueta `canonical` para que apunte siempre a la URL preferida y añade directivas de `noindex` a las páginas de staging o resultados de búsqueda interna."*

### 4. Implementación de Favicons e Iconos de App
> *"Ayúdame a configurar todos los **iconos del sitio**. Necesito el favicon estándar, el `apple-touch-icon` para dispositivos iOS y un archivo `manifest.json` válido para que la aplicación se pueda instalar y tenga un color de tema (`theme-color`) coherente con mi marca."*

### 5. Datos Estructurados para Resultados Enriquecidos (JSON-LD)
> *"Añade **datos estructurados (JSON-LD)** a mis páginas de producto. Quiero que Google muestre el precio, la disponibilidad y las reseñas directamente en los resultados de búsqueda. Asegúrate de que el JSON sea válido y refleje exactamente el contenido que se ve en la página."*

---

### 💡 Reglas de oro para Metadata:
*   **Consistencia Total:** El título, la descripción y la URL deben coincidir en todas las etiquetas (estándar, Open Graph y Twitter). La discrepancia confunde a los motores de búsqueda y a los algoritmos de redes sociales.
*   **URLs Absolutas:** Para las imágenes de previsualización social, usa siempre URLs absolutas (ej. `https://tusitio.com/og-image.jpg`). Las URLs relativas suelen fallar en la mayoría de las plataformas.
*   **Mantenlo Simple:** Evita el "keyword stuffing" (relleno de palabras clave). Escribe títulos y descripciones que sean atractivos para humanos; si es bueno para el usuario, suele ser bueno para el SEO.
*   **Un solo lugar:** Define tus metadatos en un solo lugar por página para evitar conflictos entre diferentes sistemas (como plugins de SEO y código manual).

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Alcance:** Títulos, descripciones, canonicals, robots, Open Graph, Twitter Cards, favicons, manifest, JSON-LD, hreflang y etiquetas HTML lang.
*   **Salida:** Código HTML limpio o configuraciones para frameworks como Next.js Metadata API o React Helmet.
*   **Prioridad:** Corrección de duplicados e indexación (Prioridad 1) → Títulos y descripciones (Prioridad 2) → Redes sociales (Prioridad 3).
