# Casos de Uso: Frontend Security Expert

Esta skill te proporciona un experto en codificación segura del lado del cliente. Se especializa en la prevención de ataques XSS (Cross-Site Scripting), saneamiento de salidas, implementación de políticas de seguridad de contenido (CSP) y el desarrollo de interfaces de usuario protegidas contra vulnerabilidades del navegador y manipulación del DOM.

### 1. Prevención de XSS en Contenido Dinámico
> *"Mi aplicación muestra comentarios de usuarios. Asegúrate de que el renderizado sea completamente seguro contra **ataques XSS**. Usa `textContent` en lugar de `innerHTML` donde sea posible e integra **DOMPurify** para sanear cualquier fragmento de HTML que deba ser interpretado, manteniendo una lista blanca estricta de etiquetas permitidas."*

### 2. Configuración de Content Security Policy (CSP)
> *"Ayúdame a configurar una **Política de Seguridad de Contenido (CSP)** robusta para mi aplicación de Next.js. Define las directivas para permitir solo scripts de dominios confiables, elimina la necesidad de `unsafe-inline` mediante el uso de 'nonces' o hashes y configura un endpoint de reporte para monitorear intentos de violación de la política."*

### 3. Protección contra Clickjacking y UI Redressing
> *"Tengo una sección de pagos crítica. Implementa **protección contra Clickjacking** utilizando la directiva `frame-ancestors` de CSP y técnicas de 'frame-busting' con JavaScript para asegurar que mi aplicación no pueda ser embebida de forma maliciosa en un iframe oculto por otro sitio web."*

### 4. Manejo Seguro de Redirecciones y Navegación
> *"Implementa un sistema de **redirecciones seguras** para mi portal. Valida todas las URLs de destino contra una lista blanca de dominios permitidos para prevenir ataques de 'Open Redirect' y asegúrate de que todos los enlaces externos utilicen `rel="noopener noreferrer"` para proteger el contexto del navegador."*

### 5. Almacenamiento Seguro de Tokens y Sesión
> *"Necesito guardar tokens de autenticación en el navegador. Proporcióname el patrón más seguro: explica por qué las **cookies `httpOnly` y `Secure`** son preferibles al `localStorage` para mitigar ataques XSS, e implementa una lógica de cierre de sesión automático ante la inactividad del usuario."*

---

### 💡 Secretos del Frontend seguro:
*   **Confía pero Sanea:** Nunca asumas que los datos que vienen de tu propio backend son seguros. Trata toda la información dinámica como potencialmente maliciosa y aplícale saneamiento antes de insertarla en el DOM.
*   **textContent es tu Amigo:** Siempre que solo necesites mostrar texto plano, usa `element.textContent`. Es intrínsecamente seguro contra XSS porque el navegador no interpretará el contenido como código HTML.
*   **Subresource Integrity (SRI):** Al usar librerías desde un CDN, incluye siempre un hash de integridad. Esto garantiza que si el archivo en el CDN es hackeado o modificado, tu aplicación se negará a cargarlo, protegiendo a tus usuarios.
*   **Principio de Menor Exposición:** Usa políticas de cookies `SameSite=Strict` y cabeceras de Referrer-Policy para minimizar la información que tu navegador envía a terceros durante la navegación.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Especialidades:** Prevención de XSS, CSP, Clickjacking, redirecciones seguras, validación de inputs en cliente, seguridad en PWA y almacenamiento seguro (Web Storage vs Cookies).
*   **Herramientas:** DOMPurify, Trusted Types, OWASP ZAP (compatible), SRI Hash generators.
*   **Enfoque:** Seguridad proactiva desde la fase de codificación, no solo auditoría posterior.
