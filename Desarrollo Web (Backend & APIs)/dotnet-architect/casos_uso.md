# Casos de Uso: .NET Architect

Esta skill convierte a Antigravity en un arquitecto de backend experto en el ecosistema .NET, especializado en C#, ASP.NET Core, Entity Framework y patrones de aplicaciones empresariales a gran escala.

### 1. Diseño de Arquitectura Limpia (Clean Architecture)
> *"Diseña la estructura de mi nuevo proyecto utilizando **Clean Architecture (Onion Architecture)**. Necesito ver la separación entre las capas de Dominio, Aplicación, Infraestructura y API, asegurando que el núcleo del negocio no tenga dependencias de frameworks externos."*

### 2. Implementación de CQRS con MediatR
> *"Ayúdame a implementar el patrón **CQRS (Command-Query Responsibility Segregation)** en mi microservicio. Utiliza la librería **MediatR** para desacoplar los controladores de los manejadores de comandos y consultas para mejorar la testabilidad y el mantenimiento."*

### 3. Hibridación de Acceso a Datos (EF Core + Dapper)
> *"Necesito una estrategia de acceso a datos eficiente. Usa **Entity Framework Core** para las operaciones de escritura (comandos) complejas y **Dapper** para las consultas de lectura pesadas de alto rendimiento. Enséñame a compartir el mismo `DbConnection` entre ambos."*

### 4. Estrategia de Caché Distribuida con Redis
> *"Diseña una **estrategia de caché multinivel (L1 en memoria / L2 en Redis)** para un catálogo de productos. Implementa el patrón 'Stale-while-revalidate' para que el usuario reciba datos rápidos mientras el sistema refresca la caché en segundo plano."*

### 5. Monitoreo y Salud del Sistema
> *"Configura **Health Checks** avanzados para mi API que verifiquen no solo que la base de datos está activa, sino también que los servicios externos (como el procesador de pagos) responden correctamente. Integra esto con **OpenTelemetry** para el rastreo distribuido."*

---

### 💡 Consejos para la arquitectura .NET:
*   **Constructores Primarios:** Utiliza los **Primary Constructors** de C# 12 para una inyección de dependencias mucho más limpia y menos verbosa en tus clases de servicio.
*   **Minimal APIs:** Para microservicios rápidos y ligeros, considera usar **Minimal APIs** en lugar de controladores tradicionales; reducen el overhead y simplifican el código de enrutamiento.
*   **Validación de Argumentos:** Usa los nuevos métodos estáticos como `ArgumentException.ThrowIfNullOrWhiteSpace(id)` para validar entradas de forma concisa y elegante.
*   **Inmutabilidad por Defecto:** Utiliza `record` para tus DTOs (Data Transfer Objects). La inmutabilidad evita efectos secundarios inesperados y hace que el flujo de datos sea más predecible.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Especialidades:** ASP.NET Core, Entity Framework Core, Dapper, MediatR, AutoMapper, Serilog y Redis.
*   **Uso:** Ideal para proyectos que requieren alta disponibilidad, seguridad empresarial y alto rendimiento en entornos locales o en la nube (Azure/AWS).
