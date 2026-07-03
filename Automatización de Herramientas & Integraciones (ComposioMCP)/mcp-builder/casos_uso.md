# Casos de Uso: MCP Server Builder - Guía de Desarrollo de Servidores de Contexto

Esta skill actúa como una guía experta para la creación de servidores MCP (Model Context Protocol) de alta calidad. Permite a los desarrolladores integrar servicios externos con LLMs mediante el diseño de herramientas bien estructuradas, siguiendo las mejores prácticas de la industria. Cubre todo el ciclo de vida: desde la investigación inicial y la planificación hasta la implementación técnica en TypeScript o Python, las pruebas con el Inspector de MCP y la creación de evaluaciones rigurosas.

### 1. Planificación y Diseño de Herramientas MCP
> *"Utiliza la skill de **mcp-builder** para diseñar un nuevo servidor MCP para nuestra API de logística. Ayúdame a decidir qué endpoints priorizar para una cobertura completa, define nombres de herramientas descriptivos y orientados a la acción (ej. `logistics_track_shipment`) y planifica cómo manejar la paginación y el filtrado de resultados para que el agente reciba solo la información relevante."*

### 2. Implementación de Infraestructura en TypeScript/Python
> *"Configura la estructura inicial de un **servidor MCP en TypeScript**. Genera el cliente de API con autenticación segura, implementa utilidades para el manejo de errores con mensajes accionables para el modelo y define los esquemas de entrada utilizando Zod para asegurar que los parámetros sean validados correctamente antes de procesar las peticiones."*

### 3. Registro de Herramientas y Anotaciones Semánticas
> *"Implementa la herramienta `create_invoice` en nuestro servidor MCP. Utiliza anotaciones semánticas como `destructiveHint: true` para advertir al modelo sobre operaciones sensibles, añade descripciones concisas y ejemplos claros en los campos de parámetros y asegura que la respuesta devuelva tanto contenido de texto como datos estructurados (structuredContent) para una mejor comprensión del agente."*

### 4. Pruebas y Control de Calidad con el Inspector de MCP
> *"Realiza un **control de calidad** de nuestro servidor MCP recién construido. Ayúdame a compilar el proyecto, utiliza el MCP Inspector para verificar que todas las herramientas están registradas correctamente y comprueba que no haya código duplicado y que la cobertura de tipos sea completa tanto en TypeScript como en Python."*

### 5. Creación de Evaluaciones (QA Pairs) para validación de LLMs
> *"Diseña un **conjunto de evaluación de 10 preguntas** para validar la efectividad de nuestro servidor MCP. Genera preguntas complejas y realistas que requieran múltiples llamadas a herramientas, verifica manualmente las respuestas y estructura el resultado en un archivo XML compatible con los frameworks de evaluación de MCP."*

---

### 💡 Secretos del Constructor de Servidores MCP:
*   **Herramientas Accionables:** Un servidor MCP es tan bueno como las tareas que permite completar. Prioriza herramientas que resuelvan flujos de trabajo completos en lugar de simplemente exponer endpoints de API individuales.
*   **Mensajes de Error Guía:** No te limites a devolver un error genérico. Diseña mensajes de error que sugieran al modelo qué paso tomar a continuación (ej. "El ID del proyecto es inválido, intenta buscar el ID correcto primero con la herramienta `list_projects`").
*   **Dualidad de Salida:** Siempre que sea posible, devuelve tanto una representación de texto legible por humanos como el objeto JSON estructurado. Esto permite que el modelo use el texto para razonar y los datos para procesos automáticos posteriores.
*   **Uso de SDKs Modernos:** Prefiere el uso de TypeScript para una mejor compatibilidad con los entornos de ejecución y mejores herramientas de linting, aunque fastMCP para Python es una excelente alternativa para desarrollos rápidos.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Lenguajes soportados:** TypeScript (recomendado) y Python.
*   **Protocolo:** Compatible con Model Context Protocol (stdio para local, HTTP para remoto).
*   **Frameworks:** Zod (TS), Pydantic (Python), MCP SDKs oficiales.
*   **Enfoque:** Extensibilidad de LLMs, diseño de herramientas semánticas y calidad de ingeniería.
