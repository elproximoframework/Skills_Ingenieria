# Casos de Uso: Frontend Developer Expert

Esta skill te convierte en un experto en desarrollo frontend moderno, especializado en **React 19+, Next.js 15+** y arquitecturas de vanguardia. Domina desde los componentes de servidor (RSC) y acciones asíncronas hasta la optimización de Core Web Vitals, accesibilidad y sistemas de diseño escalables.

### 1. Construcción de UI con React Server Components (RSC)
> *"Crea una página de **Dashboard** utilizando Next.js 15. La página debe cargar los datos del servidor de forma asíncrona mediante Server Components, utilizar **Suspense** para mostrar estados de carga granulares y permitir la actualización de datos mediante **Server Actions**."*"

### 2. Formularios con Actualizaciones Optimistas
> *"Implementa un formulario de 'Edición de Perfil' que utilice los nuevos hooks de React 19 como **`useActionState`** y **`useOptimistic`**. El usuario debe ver los cambios reflejados instantáneamente en la interfaz antes de que la petición al servidor termine."*

### 3. Optimización de Rendimiento y Core Web Vitals
> *"Analiza mi aplicación para mejorar las métricas de **LCP y CLS**. Ayúdame a implementar optimización de imágenes (`next/image`), carga diferida de componentes pesados con `dynamic` e integración de fuentes variables para reducir el tiempo de carga."*

### 4. Creación de Componentes Accesibles (a11y)
> *"Diseña una **Data Table interactiva** que sea totalmente accesible (cumpliendo WCAG 2.1 AA). Debe permitir la navegación por teclado, tener los roles ARIA correctos y ser compatible con lectores de pantalla, además de incluir ordenación y filtros."*

### 5. Gestión de Estado con Zustand y React Query
> *"Configura un sistema de gestión de estado para un carrito de compras utilizando **Zustand** para el estado local y **React Query** para sincronizar el inventario con la API. Implementa caché inteligente y re-intentos automáticos en caso de fallo de red."*

---

### 💡 Secretos del Frontend Moderno:
*   **Streaming de UI:** No hagas esperar al usuario por toda la página. Usa `loading.tsx` y límites de `Suspense` para enviar la estructura básica de la web primero y los datos pesados a medida que estén listos.
*   **Actions > UseEffect:** En React 19, prefiere usar **Actions** para las mutaciones de datos. Son más limpias, gestionan automáticamente los estados de pendiente y se integran perfectamente con el servidor.
*   **Seguridad y Tipado:** Usa **TypeScript 5.x** de forma estricta. Define interfaces claras para tus componentes y usa validación con **Zod** para asegurar que los datos que vienen de la API coinciden con lo que tu UI espera.
*   **Tailwind con Sentido:** No abuses de las clases ad-hoc. Crea componentes base con Tailwind y mantén una paleta de colores y espaciado consistente mediante la configuración de tokens de diseño.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Stack Principal:** React 19, Next.js 15, TypeScript, Tailwind CSS.
*   **Herramientas:** Turbopack/Vite, Zustand, TanStack Query, Framer Motion.
*   **Calidad:** Enfoque en accesibilidad AA, puntuaciones Lighthouse >90 y arquitectura de componentes atómicos.
