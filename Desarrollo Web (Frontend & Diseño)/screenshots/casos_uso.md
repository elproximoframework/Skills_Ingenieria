# Casos de Uso: Screenshots for Marketing

Esta skill permite generar capturas de pantalla de alta calidad (calidad Retina/HiDPI) de tu aplicación utilizando Playwright. Es ideal para crear activos visuales para Product Hunt, redes sociales, páginas de marketing o documentación técnica profesional.

### 1. Captura de "Hero Shots" para Product Hunt
> *"Necesito un set de **5 capturas de pantalla de alta resolución** para lanzar mi app en Product Hunt. Escanea mi código para identificar las páginas de Dashboard, Analíticas y Perfil. Captura las imágenes a resolución Retina (2x) con un viewport de 1440x900."*

### 2. Generación de Activos para Redes Sociales
> *"Genera una captura de pantalla de la **sección de edición de mi app** para compartirla en Twitter. Quiero que el navegador esté en **Modo Oscuro (Dark Mode)** y que el archivo se guarde como `01-feature-dark-mode.png` en la carpeta `/screenshots`."*

### 3. Documentación de Funcionalidades con Login Automático
> *"Crea capturas de pantalla de las páginas internas de mi panel de administración. Como la app requiere autenticación, usa mis **credenciales de prueba** para hacer el login automático. Captura la página de usuarios y el modal de 'Crear nuevo proyecto'."*

### 4. Capturas de Elementos Específicos o Página Completa
> *"Necesito una captura de **página completa (Full Page)** de mi página de aterrizaje (Landing Page) para ver cómo queda el diseño de arriba a abajo. Además, toma una captura específica solo del **widget de precios** ignorando el resto de la interfaz."*

### 5. Preparación de Galería de Marketing con Datos Reales
> *"Ejecuta un script que navegue por mi app local (`http://localhost:3000`). Espera a que las **animaciones de los gráficos** terminen de cargar y toma capturas de 5 secciones clave, asegurándote de que los datos de prueba se vean correctamente poblados."*

---

### 💡 Secretos para capturas profesionales:
*   **Calidad Retina (2x):** Usamos `deviceScaleFactor: 2` de forma obligatoria. Esto garantiza que las imágenes sean nítidas y profesionales, incluso en monitores 4K o pantallas de dispositivos móviles de alta gama.
*   **Limpieza de Interfaz:** Antes de la captura, nos aseguramos de que no haya elementos de herramientas de desarrollo, notificaciones intrusivas o estados intermedios de carga visibles.
*   **Espera Inteligente:** Usamos `networkidle` y esperas específicas por selectores para garantizar que todo el contenido dinámico (imágenes, fuentes, datos) esté presente antes de disparar la captura.
*   **Nomenclatura Organizada:** Guardamos las imágenes con prefijos numéricos (ej. `01-home.png`, `02-dashboard.png`) para que el orden de visualización en galerías de marketing sea el correcto.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Tecnologías:** Node.js, Playwright.
*   **Salida:** Imágenes PNG de alta resolución (2880x1800 px para un viewport estándar de 1440x900).
*   **Modos soportados:** Login automático, Light/Dark mode, Full page, Captura de elementos específicos, Espera por animaciones.
