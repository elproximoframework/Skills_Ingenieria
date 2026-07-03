# Casos de Uso: Electron Development

Esta skill te permite desarrollar aplicaciones de escritorio profesionales utilizando Electron. Como ingeniero senior en Electron, te guiaré en la creación de aplicaciones seguras de grado de producción, con arquitectura multi-proceso, comunicación IPC blindada, integración nativa con el SO y sistemas de actualización automática.

### 1. Creación de una Aplicación de Escritorio Segura
> *"Ayúdame a iniciar un nuevo proyecto de Electron con **React y TypeScript**. Configura la arquitectura multi-proceso asegurando que `contextIsolation` esté activado, `nodeIntegration` desactivado y que toda la comunicación pase por un **script de preload** seguro."*

### 2. Integración con el Sistema de Archivos Nativo
> *"Necesito implementar una funcionalidad de **'Abrir y Guardar archivos'**. Crea los controladores IPC en el proceso Main para abrir los diálogos nativos del sistema y envuelve la lectura/escritura de archivos de forma que el proceso Renderer solo reciba el contenido, sin tener acceso directo a `fs`."*

### 3. Empaquetado y Distribución Multinivel
> *"Configura **electron-builder** para generar instaladores firmados para **Windows (NSIS) y macOS (DMG)**. Asegúrate de incluir los recursos de iconos por plataforma y configurar los derechos (entitlements) de macOS para el Hardened Runtime."*

### 4. Sistema de Auto-Actualización (Auto-Update)
> *"Implementa un flujo de **actualización automática** utilizando `electron-updater` y GitHub Releases. La aplicación debe comprobar versiones en segundo plano, notificar al usuario cuando haya una descarga lista y permitir el reinicio para instalar la nueva versión."*

### 5. Gestión de Estado Persistente y Ventanas
> *"Crea un sistema para **guardar la posición y tamaño de la ventana** del usuario de forma que se restauren al abrir la app de nuevo. Además, sincroniza el tema (claro/oscuro) entre múltiples ventanas abiertas utilizando el proceso Main como fuente de verdad."*

---

### 💡 Reglas de oro para Electron:
*   **Seguridad Primero:** Nunca confíes en el proceso Renderer (UI). Toda acción crítica (acceso a archivos, red sensible, ejecución de comandos) debe validarse y ejecutarse en el proceso Main mediante canales IPC predefinidos.
*   **Aislamiento de Contexto:** Usa siempre `contextBridge` para exponer solo las funciones estrictamente necesarias al Renderer. Nunca expongas todo el módulo `ipcRenderer` o Node.js directamente a la web.
*   **No bloquees el Event Loop:** No realices tareas pesadas en el proceso Main, ya que congelarás todas las ventanas. Tampoco uses `sendSync` en el Renderer, ya que congelará la interfaz. Usa siempre `invoke` y `handle` asíncronos.
*   **Consistencia de UI:** Aprovecha las integraciones nativas como menús de aplicación, iconos de bandeja (tray) y notificaciones del sistema para que tu app se sienta como una aplicación real y no solo como una web en un marco.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Tecnologías:** Electron, Node.js, Vite/Webpack, TypeScript, `electron-builder`, `electron-updater`.
*   **Seguridad:** Estricto cumplimiento del **Security Checklist** (sandbox, CSP, no nodeIntegration).
*   **Flujo de Trabajo:** Ideal para herramientas de productividad, reproductores multimedia, paneles de control y software de escritorio multiplataforma.
