# Casos de Uso: ARM Cortex Expert - Desarrollo de Firmware Avanzado

Esta skill proporciona soporte experto para el desarrollo de firmware y drivers en microcontroladores ARM Cortex-M, optimizando el rendimiento, la seguridad y la mantenibilidad de sistemas embebidos en plataformas como Teensy, STM32, nRF52 y SAMD.

### 1. Desarrollo de Drivers de Periféricos
> *"Crea un **driver completo para I2C** en un STM32F4 utilizando la capa HAL. Implementa funciones de inicialización, lectura/escritura no bloqueante mediante interrupciones y gestiona los estados de error del bus. Incluye un ejemplo de cómo leer los registros de un sensor de temperatura externo."*

### 2. Optimización para Cortex-M7 y Gestión de Caché
> *"Configura un **buffer de DMA de 512 bytes** para una transferencia SPI de alta velocidad en un Teensy 4.1. Asegúrate de colocar el buffer en una sección de memoria no cacheada (DTCM) o implementa las barreras de memoria (`__DSB`, `__DMB`) y la limpieza de caché necesarias para evitar la corrupción de datos."*

### 3. Implementación de Sistemas de Tiempo Real (RTOS)
> *"Integra **FreeRTOS** en un proyecto nRF52 para gestionar tres tareas concurrentes: adquisición de datos de ADC, procesamiento de señales y comunicación BLE. Establece las prioridades de interrupción de NVIC correctamente para asegurar que ninguna tarea de baja prioridad bloquee las funciones críticas de radio."*

### 4. Depuración de Hardfaults y Errores Críticos
> *"Analiza un **error de Hardfault** recurrente en un microcontrolador SAMD21. Crea un manejador de excepciones que capture el frame de la pila, identifique la instrucción que causó el fallo y verifique si se trata de un acceso desalineado a memoria o una desreferencia de puntero nulo."*

### 5. Arquitectura Modular y Seguridad de Datos
> *"Diseña una **abstracción de capa HAL** para un sistema multi-MCU que utilice SPI. Implementa secciones críticas seguras utilizando `BASEPRI` en lugar de desactivar todas las interrupciones, y utiliza patrones modernos de C++17 o Rust para garantizar que los recursos compartidos no sufran condiciones de carrera."*

---

### 💡 Secretos del Desarrollo en ARM Cortex:
*   **Barreras de Memoria:** En procesadores potentes como el Cortex-M7, la ejecución fuera de orden puede hacer que los registros no se actualicen a tiempo. Usa siempre barreras de datos (`DSB/DMB`) tras configurar periféricos críticos.
*   **Alineación de DMA:** Los buffers destinados a transferencias DMA deben estar alineados a 32 bytes (el tamaño de la línea de caché). Ignorar esto es la causa número uno de errores "fantasma" en sistemas con caché activa.
*   **Prioridades de NVIC:** Recuerda que en ARM, el número de prioridad **más bajo** tiene el privilegio **más alto**. La prioridad 0 puede interrumpirlo todo, úsala con extrema precaución para evitar latencias impredecibles.
*   **Stack Guard:** Si el sistema falla aleatoriamente tras periodos largos, verifica el desbordamiento de pila. Configura la MPU para crear una "página de guarda" que dispare una excepción antes de que la pila corrompa los datos globales.

---

### ⚙️ Requisitos y Configuración
*   **Plataformas:** Teensy 4.x, STM32, nRF52, SAMD (Cortex-M0/M3/M4/M7).
*   **Lenguajes:** C, C++ (hasta C++20), Rust (Embedded HAL).
*   **Herramientas:** STM32CubeIDE, VS Code (PlatformIO/Cortex-Debug), GCC Arm Toolchain.
*   **Enfoque:** Firmware industrial, rendimiento extremo, seguridad y tiempo real determinista.
