# Casos de Uso: Binary Analysis Patterns - Ingeniería Inversa y Análisis de Código

Esta skill domina los patrones de análisis de binarios compilados, permitiendo comprender la lógica de programas sin código fuente, reconstruir estructuras de datos y detectar vulnerabilidades mediante el estudio del flujo de control y las instrucciones de ensamblador.

### 1. Reconstrucción de Lógica y Algoritmos
> *"Analiza esta función desconocida en un **binario x86-64**. Identifica si el bucle principal está realizando una operación de hashing o cifrado basándote en las constantes aritméticas y los patrones de manipulación de bits como `bsr` y `popcnt`. Recupera la firma de la función determinando los parámetros por el uso de registros RDI, RSI y RDX."*

### 2. Identificación de Estructuras de Datos
> *"Localiza y documenta una **estructura de datos compleja** en un ejecutable de Windows. Determina el tamaño de los campos mediante el offset de las instrucciones de movimiento (e.g., `[rdi+0x10]`) e identifica si se trata de una lista enlazada analizando si el último campo se utiliza como puntero en un bucle de salto condicional."*

### 3. Análisis de Flujo de Control y Switch-Cases
> *"Explica el funcionamiento de un **bloque de control de flujo** que utiliza una tabla de saltos (`jump table`). Determina todos los casos posibles del `switch` original, identifica el caso por defecto y mapea las direcciones de memoria a las que saltará la ejecución basándote en el índice del registro EAX."*

### 4. Automatización con Scripts de Análisis
> *"Crea un script de **Ghidra (Java/Python)** o **IDA Pro (IDAPython)** que busque automáticamente todas las llamadas a funciones peligrosas como `strcpy` o `sprintf`. Haz que el script analice el origen de los datos de entrada para verificar si están limitados por una comprobación de tamaño previa."*

### 5. Análisis Multi-arquitectura (ARM/x64)
> *"Compara las **convenciones de llamada** entre una versión ARM64 y una x86-64 del mismo binario. Identifica cómo se pasan los argumentos en la pila cuando se superan los registros disponibles (X0-X7 en ARM, RCX/RDX/R8/R9 en Windows x64) y reconstruye el epílogo de la función para verificar la integridad del puntero de retorno."*

---

### 💡 Secretos del Análisis de Binarios:
*   **Artefactos del Optimizador:** Los compiladores modernos a menudo "desEnrollan" bucles o fusionan funciones pequeñas. No esperes una correspondencia 1:1 con el código fuente original; busca la intención semántica de las instrucciones.
*   **Identificación de Tipos:** Observa el tamaño de los registros: las operaciones de 1 byte suelen indicar booleanos o chars, las de 4 bytes indican enteros o floats, y las de 8 bytes suelen ser punteros o doubles en sistemas de 64 bits.
*   **RIP-Relative Addressing:** En binarios modernos (PIE), las referencias a datos globales no son direcciones fijas sino relativas al puntero de instrucción actual. Calcula siempre el offset real para localizar variables globales.
*   **Strings como Pistas:** Las cadenas de texto de error o logs son las mejores amigas del analista. Úsalas para renombrar funciones genéricas (e.g., `sub_401230`) basándote en el mensaje que imprimen (e.g., `error_initializing_database`).

---

### ⚙️ Requisitos y Configuración
*   **Arquitecturas:** x86, x86-64, ARM (AArch32/AArch64), MIPS.
*   **Herramientas:** Ghidra, IDA Pro, Binary Ninja, Radare2.
*   **Conocimientos:** Ensamblador, Convenciones de llamada (System V, MS x64), Formatos ELF/PE.
*   **Enfoque:** Ingeniería inversa, auditoría de seguridad, interoperabilidad y análisis forense de malware.
