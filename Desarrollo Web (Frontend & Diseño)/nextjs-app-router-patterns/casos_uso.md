# Casos de Uso: Next.js App Router Patterns

Esta skill te permite dominar la arquitectura del **App Router de Next.js (versión 14+)**. Aprende a utilizar de forma experta los Server Components, el streaming de UI, las rutas paralelas y las Server Actions para construir aplicaciones web de alto rendimiento y escala completa.

### 1. Implementación de React Server Components (RSC)
> *"Diseña una página de catálogo de productos que utilice **Server Components** por defecto para mejorar el SEO y reducir la carga de JavaScript en el cliente. Configura el fetching de datos directamente en el componente asíncrono y maneja los estados de carga usando límites de **Suspense**."*

### 2. Mutaciones de Datos con Server Actions
> *"Crea un formulario de registro que utilice **Server Actions** para manejar el envío de datos al servidor sin necesidad de crear endpoints de API manuales. Incluye validación del lado del servidor y gestión de estados de éxito/error directamente en el flujo de la acción."*

### 3. Streaming de UI y Carga Progresiva
> *"Configura un sistema de **streaming** para un panel de control con múltiples widgets pesados. Usa archivos `loading.tsx` para mostrar esqueletos de carga instantáneos y asegura que los datos se envíen al navegador de forma progresiva a medida que cada widget esté listo."*

### 4. Rutas Paralelas e Interceptadas (Modales)
> *"Implementa el patrón de **Rutas Paralelas** para mostrar una vista previa de un usuario en un modal sobre la página actual sin perder el contexto de navegación. El modal debe tener su propia URL y ser compartible."*

### 5. Estrategias de Caché y Revalidación
> *"Configura una estrategia de almacenamiento en caché para una sección de noticias. Quiero que los datos se cacheen de forma estática pero se revaliden automáticamente cada 10 minutos utilizando **Incremental Static Regeneration (ISR)** a través de la función `revalidate` de Next.js."*

---

### 💡 Secretos del App Router:
*   **Servidor por Defecto:** En el App Router, todos los componentes son Server Components por defecto. Solo usa `'use client'` cuando necesites interactividad (hooks como `useState`, `useEffect`) o APIs del navegador.
*   **Fetching Granular:** No busques todos los datos en la página raíz. Realiza el fetching de datos lo más cerca posible de donde se consumen; Next.js deducirá automáticamente las peticiones duplicadas.
*   **Archivos de Carpeta Especiales:** Aprovecha los archivos `layout.tsx`, `template.tsx`, `error.tsx`, `loading.tsx` y `not-found.tsx` para manejar de forma declarativa toda la experiencia de usuario en cada segmento de la ruta.
*   **Acciones para Todo:** Las Server Actions no solo sirven para formularios. Puedes llamarlas desde botones normales o efectos para realizar mutaciones de datos potentes, seguras y tipadas de extremo a extremo.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Versión:** Optimizado para Next.js 14 y 15.
*   **Tecnologías:** React Server Components, Server Actions, Suspense, Parallel Routes, ISR.
*   **Documentación Adicional:** Consulta `resources/implementation-playbook.md` para ver ejemplos de implementación paso a paso y diagramas de flujo de datos.
