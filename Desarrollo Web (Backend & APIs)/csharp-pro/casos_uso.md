# Casos de Uso: C# Pro

Esta skill te permite trabajar con un experto en C# y el ecosistema .NET, especializado en el desarrollo de aplicaciones empresariales, microservicios y el uso de características modernas del lenguaje para crear código limpio, seguro y de alto rendimiento.

### 1. Desarrollo con C# Moderno (v8.0 - v13+)
> *"Actualiza mi código antiguo de C# para usar características modernas como **Records** para objetos de datos inmutables, **Pattern Matching** para simplificar la lógica de las condiciones y **Nullable Reference Types** para evitar los errores de referencia nula en tiempo de ejecución."*

### 2. Implementación de APIs con ASP.NET Core
> *"Diseña una API REST utilizando **ASP.NET Core**. Implementa la inyección de dependencias nativa, configura el middleware de autenticación con JWT y utiliza **Entity Framework Core** con el patrón de migraciones para gestionar la base de datos."*

### 3. Programación Asíncrona Robusta (Async/Await)
> *"Revisa mi código de acceso a datos para asegurarte de que estamos utilizando **async/await** correctamente en todas las capas. Evita bloqueos como `.Result` o `.Wait()` y añade una gestión de excepciones adecuada para tareas asíncronas."*

### 4. Optimización de Memoria y Rendimiento
> *"Tengo un cuello de botella al procesar grandes volúmenes de texto. Ayúdame a optimizar el código utilizando **Span<T>** y **Memory<T>** para reducir las asignaciones en el heap y mejorar la velocidad de procesamiento de datos."*

### 5. Pruebas Unitarias y Mocking
> *"Escribe un conjunto de pruebas unitarias para mi servicio de lógica de negocio utilizando **xUnit**. Necesito mockear las dependencias externas con **Moq** y utilizar **FluentAssertions** para que las comprobaciones de los tests sean más legibles."*

---

### 💡 Consejos para el experto en C#:
*   **Composición sobre Herencia:** Siempre que sea posible, prefiere componer objetos en lugar de crear jerarquías de herencia profundas. Facilita el mantenimiento y las pruebas unitarias.
*   **LINQ con Cuidado:** LINQ es muy potente y legible, pero puede ser lento en secciones de código críticas si se usa de forma indiscriminada (especialmente con grandes colecciones). Evalúa si un bucle simple es mejor en esos casos.
*   **Documentación XML:** Añade siempre comentarios XML (`///`) a tus métodos y clases públicas. .NET utiliza esta información para generar documentación automática e IntelliSense de alta calidad.
*   **Configuración Fuertemente Tipada:** Evita leer configuraciones de archivos JSON usando strings. Utiliza el patrón de opciones (`IOptions<T>`) para tener configuraciones seguras y tipadas en toda tu aplicación.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Frameworks compatibles:** .NET Core, .NET 5/6/7/8/9, ASP.NET Core, Entity Framework Core, MAUI, etc.
*   **Herramientas recomendadas:** Visual Studio / VS Code, NuGet, BenchmarkDotNet, xUnit y EditorConfig.
*   **Estándares:** Sigue las directrices oficiales de codificación de Microsoft para .NET.
