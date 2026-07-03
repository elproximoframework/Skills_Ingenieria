# Casos de Uso: React Best Practices (Vercel)

Esta skill contiene la guía exhaustiva de optimización de rendimiento para aplicaciones React y Next.js mantenida por **Vercel Engineering**. Incluye 45 reglas críticas priorizadas por impacto, permitiendo auditorías de código, refactorizaciones y generación de componentes de alto rendimiento.

### 1. Eliminación de "Waterfalls" de Carga (Prioridad Crítica)
> *"Mi aplicación se siente lenta al cargar. Revisa mis peticiones de datos asíncronas. Ayúdame a **paralelizar operaciones independientes** mediante `Promise.all()` y asegura que los `await` solo se realicen en las ramas de código donde realmente se necesitan, evitando bloqueos innecesarios."*

### 2. Optimización del Tamaño del Bundle
> *"El archivo JavaScript de mi aplicación pesa demasiado. Ayúdame a implementar **importaciones directas** (evitando 'barrel files'), configura la carga dinámica de componentes pesados mediante `next/dynamic` y enséñame a diferir la carga de analíticas y scripts de terceros hasta después de la hidratación."*

### 3. Rendimiento en el Servidor (Next.js)
> *"Optimiza la renderización en el lado del servidor de mi página de inicio. Utiliza **`React.cache()`** para deduplicar peticiones dentro de la misma solicitud y minimiza la cantidad de datos que se pasan de Server Components a Client Components para reducir el peso de la hidratación."*

### 4. Optimización de Re-renderizaciones (Client-Side)
> *"Tengo componentes que se vuelven a renderizar constantemente sin necesidad. Ayúdame a **extraer el trabajo costoso a `useMemo`**, enséñame a usar `startTransition` para actualizaciones no urgentes y a suscribirme a booleamos derivados en lugar de a estados de objetos completos."*

### 5. Rendimiento de JavaScript y Renderizado de UI
> *"Mejora la velocidad de procesamiento de mis listas largas. Implementa **`content-visibility`** para elementos fuera de la vista, agrupa cambios de CSS para evitar múltiples reflujos (reflows) y optimiza los bucles de JavaScript mediante el uso de `Map`/`Set` para búsquedas rápidas (O(1))."*

---

### 💡 Secretos del Rendimiento (Vercel-level):
*   **Async-Parallel:** Si dos peticiones no dependen una de la otra, cárgalas siempre en paralelo. Un milisegundo ahorrado en el servidor es un milisegundo menos de espera para el usuario.
*   **Lazy Init:** Para estados iniciales costosos (como leer de `localStorage`), pasa una función a `useState` en lugar del valor directo para que solo se ejecute una vez.
*   **Evita && para Renderizado:** Usa operadores ternarios (`condition ? <Comp /> : null`) en lugar de `&&`. El operador `&&` puede renderizar accidentalmente `0` o `NaN` en la UI si el valor no es un booleano puro.
*   **Suspense por defecto:** Divide tu UI en límites de `Suspense`. Esto permite a Next.js hacer "streaming" del contenido al navegador, haciendo que la página parezca instantánea incluso si algunos datos tardan en cargar.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Referencia:** Guía oficial de Vercel Engineering para React y Next.js.
*   **Métricas objetivo:** Reducción de TBT (Total Blocking Time), LCP y tamaño del bundle principal.
*   **Uso:** Ideal para revisiones de código (Code Reviews), optimización de productos en producción y configuración de nuevas arquitecturas escalables.
