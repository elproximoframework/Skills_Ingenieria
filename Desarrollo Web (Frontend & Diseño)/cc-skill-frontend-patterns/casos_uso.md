# Casos de Uso: Frontend Development Patterns

Esta skill proporciona patrones avanzados de desarrollo frontend para React y Next.js. Cubre desde la gestión de estado y hooks personalizados hasta la optimización de rendimiento, animaciones fluidas y accesibilidad (a11y), permitiendo construir interfaces de usuario profesionales y escalables.

### 1. Composición de Componentes Complejos
> *"Ayúdame a diseñar un sistema de **Tabs** utilizando el patrón de **Compound Components**. Quiero que el componente sea flexible para que el usuario pueda definir las etiquetas y el contenido por separado, manteniendo el estado de la pestaña activa en un contexto interno de React."*

### 2. Creación de Hooks Personalizados para Lógica Reutilizable
> *"Necesito un hook llamado **`useAsync`** que gestione el estado de carga (`loading`), error (`error`) y los datos (`data`) de cualquier promesa. Debe incluir una función `execute` para disparar la acción manualmente y ser completamente genérico."*

### 3. Optimización de Listas Largas (Virtualización)
> *"Tengo una lista de más de 10,000 elementos que hace que la página se congele. Ayúdame a implementar **virtualización** con `@tanstack/react-virtual` para que solo se rendericen en el DOM los elementos que son visibles actualmente en la pantalla."*

### 4. Animaciones Fluidas con Framer Motion
> *"Crea una animación de **entrada y salida (AnimatePresence)** para una lista de tareas. Cuando se añade una tarea, debe deslizarse desde abajo, y cuando se elimina, debe desvanecerse hacia la derecha. Asegúrate de añadir una transición de diseño (`layout`) para que los demás elementos se reubiquen suavemente."*

### 5. Gestión de Errores con Error Boundaries
> *"Implementa un **Error Boundary** global que capture cualquier error en la jerarquía de componentes. Debe mostrar una pantalla de 'fallback' amigable con un botón para reintentar la carga del componente fallido, evitando que toda la aplicación se rompa."*

---

### 💡 Patrones frontend indispensables:
*   **Composición > Herencia:** Evita crear componentes gigantes con muchas props. Usa la composición (`children`) para crear piezas pequeñas y reutilizables que el desarrollador pueda combinar libremente.
*   **Memoización Inteligente:** Usa `useMemo` y `useCallback` solo cuando sea necesario (cálculos costosos o funciones pasadas a componentes envueltos en `React.memo`). La optimización prematura suele ser contraproducente.
*   **Gestión de Foco:** Para la accesibilidad (a11y), asegúrate de gestionar el foco del teclado, especialmente en modales y menús desplegables. El usuario debe poder navegar por toda la app usando solo el teclado.
*   **Debounce y Throttle:** Usa técnicas de debounce para búsquedas en tiempo real para evitar realizar peticiones a la API en cada pulsación de tecla, mejorando el rendimiento y reduciendo la carga del servidor.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Frameworks:** React, Next.js (App Router y Pages).
*   **Librerías recomendadas:** Framer Motion, TanStack Query, TanStack Virtual, Zod y Lucide React.
*   **Salida:** Código TypeScript moderno, limpio y siguiendo las mejores prácticas de la comunidad de React.
