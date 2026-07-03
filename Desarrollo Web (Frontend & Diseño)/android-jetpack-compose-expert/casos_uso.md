# Casos de Uso: Android Jetpack Compose Expert

Esta skill proporciona una guía experta para construir interfaces de usuario modernas en Android utilizando Jetpack Compose. Cubre desde la gestión de estado con ViewModels hasta la navegación segura por tipos, animaciones complejas y optimización de rendimiento siguiendo los estándares de Material Design 3.

### 1. Creación de Pantallas con State Management (MVVM)
> *"Ayúdame a diseñar una **pantalla de perfil de usuario** en Jetpack Compose. Necesito crear un `ViewModel` que exponga el estado mediante `StateFlow`, manejar los estados de carga y error, y separar los componentes composables para que sean testeables y reutilizables."*

### 2. Navegación Segura por Tipos (Type-Safe Navigation)
> *"Configura el **NavHost** para mi aplicación utilizando el nuevo sistema de navegación segura por tipos de Compose. Crea destinos para 'Home' y 'ProductDetail', pasando un objeto serializable como argumento al navegar entre pantallas."*

### 3. Implementación de Animaciones y Side Effects
> *"Quiero añadir una **animación de entrada suave** a una lista de elementos. Enséñame a usar `AnimatedVisibility` y cómo manejar efectos secundarios como mostrar un 'Snackbar' después de una acción exitosa utilizando `LaunchedEffect`."*

### 4. Optimización de Rendimiento y Recomposición
> *"Mi aplicación se siente lenta al hacer scroll en una lista compleja. Ayúdame a analizar el código para identificar **recomposiciones innecesarias**, enséñame a usar `remember` y `derivedStateOf`, y a marcar mis modelos de datos como `@Immutable` o `@Stable`."*

### 5. Migración de XML a Compose (Interoperabilidad)
> *"Tengo un proyecto antiguo con layouts en XML. Ayúdame a integrar un nuevo componente de Compose dentro de un **Fragmento existente** utilizando `ComposeView`, y explícame cómo pasar datos entre el sistema de vistas antiguo y el nuevo."*

---

### 💡 Buenas prácticas en Jetpack Compose:
*   **Componibles Sin Estado (Stateless):** Divide tus componentes en "Smart" (gestión de estado) y "Dumb" (solo renderizado). Esto facilita enormemente las pruebas unitarias y la previsualización en Android Studio.
*   **Hoisting de Estado:** Eleva el estado al ancestro común más cercano para que los componentes hijos sean más puros y predecibles.
*   **Evita Lógica en la UI:** No realices cálculos pesados (como filtrar listas) directamente en el cuerpo del Composable. Hazlo en el ViewModel o envuelve el cálculo en un `remember`.
*   **Material 3:** Aprovecha los componentes de Material 3 (`Scaffold`, `TopAppBar`, `FloatingActionButton`) para obtener una apariencia moderna y soporte nativo para temas dinámicos (Material You).

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Herramientas:** Android Studio (versión reciente), Kotlin 1.9+, Jetpack Compose BOM.
*   **Arquitectura:** Recomendado el uso de **Hilt** para inyección de dependencias y **Corrutinas** para operaciones asíncronas.
*   **Librerías clave:** Navigation Compose, Lifecycle Compose, Coil (para imágenes), Room (base de datos).
