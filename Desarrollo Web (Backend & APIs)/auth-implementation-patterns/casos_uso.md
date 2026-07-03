# Casos de Uso: Auth Implementation Patterns

Esta skill permite implementar sistemas de autenticación y autorización seguros y escalables utilizando estándares de la industria como JWT, OAuth2, gestión de sesiones y control de acceso basado en roles (RBAC).

### 1. Implementación de Autenticación con JWT
> *"Ayúdame a implementar un sistema de autenticación basado en **JWT (JSON Web Tokens)** para mi API de Node.js. Necesito generar el access token, gestionar los refresh tokens de forma segura en la base de datos y configurar el middleware para proteger las rutas privadas."*

### 2. Integración de Login Social (OAuth2)
> *"Quiero permitir que mis usuarios inicien sesión con **Google y GitHub**. Guíame en el flujo de OAuth2, desde la redirección del usuario hasta el intercambio del código de autorización por un token y la creación automática del perfil de usuario en nuestra base de datos."*

### 3. Diseño de Control de Acceso (RBAC)
> *"Diseña un sistema de **Control de Acceso Basado en Roles (RBAC)** para mi plataforma. Necesito definir permisos para roles de 'Admin', 'Editor' y 'Visualizador', y crear una función que verifique si el usuario actual tiene el permiso necesario para ejecutar una acción específica."*

### 4. Gestión Segura de Sesiones
> *"Explícame cómo implementar una **gestión de sesiones** robusta utilizando cookies seguras (`HttpOnly`, `SameSite=Strict`, `Secure`) y Redis para almacenar el estado de la sesión en el servidor. ¿Cómo gestionamos el cierre de sesión en todos los dispositivos?"*

### 5. Auditoría y Seguridad de Credenciales
> *"Revisa mi código actual de registro de usuarios. Asegúrate de que las contraseñas se están cifrando correctamente con **Argon2 o BCrypt** con una sal (salt) adecuada y de que no estamos registrando ningún secreto o token en los logs de la aplicación."*

---

### 💡 Consejos para la seguridad de autenticación:
*   **Nunca Inventes tu Criptografía:** Usa siempre librerías estándares y probadas para el hash de contraseñas y la firma de tokens.
*   **Principio de Menor Privilegio:** Otorga a los usuarios y servicios solo los permisos estrictamente necesarios para realizar su función.
*   **Tokens de Larga vs Corta Duración:** Usa Access Tokens con vida corta (minutos) y Refresh Tokens con vida larga (días) guardados de forma segura para mejorar la seguridad y la experiencia de usuario.
*   **Seguridad en Cookies:** Si usas cookies para sesiones, actívalas siempre como `HttpOnly` para evitar ataques XSS y `Secure` para obligar al uso de HTTPS.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**. Esta es una skill de implementación lógica y patrones de seguridad.
*   **Estándares:** Experto en **JWT, OAuth2, OpenID Connect (OIDC), SAML y RBAC/ABAC**.
*   **Documentación Adicional:** Consulta `resources/implementation-playbook.md` para ver diagramas de flujo de autenticación y ejemplos de código por lenguaje.
