# Casos de Uso: C Pro

Esta skill te permite trabajar con un experto en programación en C, especializado en sistemas de alto rendimiento, gestión de memoria de bajo nivel y programación de sistemas. Ideal para proyectos donde la eficiencia y el control de recursos son críticos.

### 1. Gestión Avanzada de Memoria
> *"Ayúdame a implementar una **lista enlazada dinámica** en C. Asegúrate de gestionar correctamente el `malloc` y `free` para evitar fugas de memoria (memory leaks). También, añade una función para verificar si la asignación de memoria falló."*

### 2. Programación de Sistemas y Llamadas (POSIX)
> *"Necesito escribir un programa que cree un **proceso hijo (fork)** y comunique datos entre el padre y el hijo mediante una tubería (pipe). Incluye el manejo de señales y asegúrate de que sea compatible con el estándar POSIX."*

### 3. Desarrollo para Sistemas Embebidos
> *"Estoy trabajando en un microcontrolador con recursos muy limitados. Optimiza este código en C para **minimizar el uso del stack** y utiliza punteros de forma eficiente para manipular registros de hardware directamente."*

### 4. Depuración y Análisis de Código (Valgrind)
> *"Mi programa en C está dando un error de 'Segmentation Fault'. Ayúdame a analizar el código, enséñame a usar **Valgrind** para localizar el acceso ilegal a la memoria y propón una solución robusta."*

### 5. Multi-threading con Pthreads
> *"Implementa un patrón de **Productor-Consumidor** utilizando hilos (`pthreads`) en C. Necesito que utilices mutexes y variables de condición para evitar condiciones de carrera (race conditions) y asegurar la sincronización."*

---

### 💡 Consejos para el experto en C:
*   **Propiedad de Memoria:** Define claramente quién es el "dueño" de cada bloque de memoria asignado dinámicamente. El que hace el `malloc` debería ser el que hace el `free`, o bien debe haber una regla clara de transferencia.
*   **Flags de Compilación:** Compila siempre con `-Wall -Wextra -Werror`. Estos flags te avisarán de posibles problemas (como variables no inicializadas o comparaciones dudosas) antes incluso de ejecutar el código.
*   **Static Analysis:** Utiliza herramientas como `clang-tidy` o `cppcheck` para detectar problemas de lógica antes de la compilación.
*   **Seguridad:** Ten especial cuidado con los desbordamientos de búfer (buffer overflows). Usa siempre funciones seguras (como `snprintf` en lugar de `sprintf`) para manejar cadenas de texto.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Estándares:** Sigue los estándares **C99/C11**.
*   **Herramientas recomendadas:** GCC/Clang, Makefile, Valgrind, GDB y linters estáticos.
*   **Salida Esperada:** Código C limpio, archivos de cabecera (.h) con guardas de inclusión y unit tests si es necesario.
