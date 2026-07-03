# Casos de Uso: Security Review Expert

Esta skill garantiza que todo tu código siga las mejores prácticas de seguridad e identifica vulnerabilidades potenciales antes de que lleguen a producción. Es fundamental al implementar autenticación, manejar entradas de usuario, trabajar con secretos, crear endpoints de API o integrar pagos.

### 1. Gestión Segura de Secretos y Credenciales
> *"Revisa mi código para asegurar que no haya **claves de API o contraseñas hardcodeadas**. Ayúdame a configurar las variables de entorno correctamente, verifica que el archivo `.env.local` esté en `.gitignore` y asegúrate de que los secretos solo se accedan a través de `process.env` con validaciones de existencia."*

### 2. Validación de Entradas y Prevención de Inyección SQL
> *"Tengo un formulario de registro de usuarios. Implementa una **validación estricta con Zod** para el correo, nombre y edad. Además, revisa mis consultas a la base de datos para asegurar que todas usen consultas parametrizadas, eliminando cualquier riesgo de inyección SQL por concatenación de strings."*

### 3. Implementación de Autenticación y Autorización Robusta
> *"Configura el manejo de tokens JWT de forma segura. Asegúrate de que los tokens se guarden en **cookies `httpOnly` y `Secure`** en lugar de `localStorage` para prevenir ataques XSS. Implementa también verificaciones de roles (RBAC) para que solo los administradores puedan acceder a las rutas de borrado."*

### 4. Protección contra XSS y CSRF
> *"Mi aplicación permite a los usuarios publicar contenido con HTML. Usa **DOMPurify** para sanear cualquier entrada de usuario antes de renderizarla y configura las cabeceras de Content Security Policy (CSP). Implementa también la protección contra ataques CSRF mediante el uso de tokens de validación y cookies `SameSite=Strict`."*

### 5. Limitación de Tasa (Rate Limiting) y Exposición de Datos
> *"Protege mi API contra ataques de fuerza bruta y denegación de servicio. Implementa **Rate Limiting** en todos los endpoints, con límites más estrictos para operaciones costosas como las búsquedas. Asegúrate también de que los mensajes de error sean genéricos para el usuario y no filtren información interna del servidor o stack traces."*

---

### 💡 Principios de Seguridad Críticos:
*   **Whitelisting sobre Blacklisting:** En lugar de intentar bloquear lo que sabes que es malo, permite solo lo que sabes que es bueno. Esto es vital en la validación de archivos y entradas de texto.
*   **Seguridad por Capas (Defense in Depth):** No confíes en una sola medida. Combina validación en el cliente, validación en el servidor, RLS (Row Level Security) en la base de datos y cabeceras de seguridad en el navegador.
*   **Mínimo Privilegio:** Cada componente y usuario debe tener solo los permisos estrictamente necesarios para realizar su función. No uses cuentas de administrador para tareas rutinarias de la aplicación.
*   **Auditoría de Dependencias:** Ejecuta `npm audit` regularmente. Una librería de terceros vulnerable es una puerta trasera abierta en tu aplicación.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Alcance:** OWASP Top 10, XSS, CSRF, Inyección SQL, Rate Limiting, CORS, Gestión de Secretos, Seguridad en Blockchain (Solana), RLS (Supabase).
*   **Flujo:** Implementación de medidas preventivas → Auditoría de código → Pruebas de seguridad automatizadas → Checklist de pre-despliegue.
*   **Checklist Pre-Despliegue:** Auditoría de secretos, validación de inputs, parametrización SQL, saneamiento XSS, protección CSRF y revisión de dependencias.
