# Casos de Uso: Firmware Analyst - Auditoría y Análisis de Dispositivos IoT

Esta skill está diseñada para analistas de seguridad y desarrolladores que necesitan inspeccionar, extraer y auditar el software interno (firmware) de dispositivos embebidos e IoT, identificando vulnerabilidades críticoas y configuraciones inseguras.

### 1. Extracción y Desempaquetado de Firmware
> *"Utiliza **binwalk v3** para analizar un archivo `.bin` descargado de la web del fabricante. Realiza una extracción recursiva (`matryoshka`) para obtener el sistema de archivos SquashFS interno y monta la imagen resultante para explorar los archivos de configuración en el directorio `/etc`."*

### 2. Búsqueda de Credenciales y Secretos
> *"Realiza un **análisis de strings** masivo sobre el sistema de archivos extraído. Busca claves privadas RSA, tokens de API de servicios en la nube y contraseñas de administrador cifradas en archivos `passwd` o `shadow`. Identifica si hay cuentas de "puerta trasera" (backdoors) con nombres de usuario genéricos."*

### 3. Emulación para Pruebas Dinámicas
> *"Configura un entorno de **emulación con QEMU** para ejecutar el binario del servidor web (`httpd`) de un router MIPS. Utiliza `chroot` para simular el entorno del dispositivo y lanza ataques de prueba para verificar si las entradas de usuario en la interfaz web son vulnerables a inyección de comandos."*

### 4. Auditoría de Interfaces de Hardware
> *"Proporciona una guía paso a paso para conectar un **analizador lógico** a los pines de UART de una placa de desarrollo. Indica cómo identificar la tasa de baudios correcta para capturar los mensajes de arranque del sistema (U-Boot) y cómo interrumpir el proceso de boot para obtener una shell con privilegios de root."*

### 5. Análisis de Superficie de Ataque
> *"Escanea los binarios ejecutables del firmware utilizando **checksec**. Identifica cuáles carecen de protecciones modernas como Stack Cannaries, NX (No-Execute) o ASLR, y prioriza el análisis de aquellos servicios expuestos a la red que manejan datos del usuario sin validación."*

---

### 💡 Secretos del Análisis de Firmware:
*   **Análisis de Entropía:** Si binwalk no detecta nada, usa el gráfico de entropía. Una entropía plana y alta (cercana a 1.0) suele indicar que el firmware está cifrado o comprimido con un algoritmo desconocido, requiriendo un análisis del gestor de arranque.
*   **Sistemas de Archivos No Estándar:** Muchos fabricantes usan variantes modificadas de SquashFS. Herramientas como `sasquatch` son vitales para extraer datos que las versiones estándar del sistema operativo no pueden leer.
*   **Debug Interfaces:** JTAG y UART son las minas de oro del hardware. A menudo, aunque la shell de usuario esté protegida, los mensajes de log durante el arranque revelan rutas de archivos, versiones de kernels y hasta contraseñas en texto plano.
*   **Vulnerabilidades de Command Injection:** En sistemas embebidos, es extremadamente común ver llamadas a `system()` o `popen()` concatenando entradas de usuario. Busca patrones de `sprintf(cmd, "ping %s", input)` para encontrar fallos de ejecución remota de código (RCE).

---

### ⚙️ Requisitos y Configuración
*   **Herramientas Software:** Binwalk, QEMU, Ghidra, Firmadyne, jefferson, ubi_reader.
*   **Herramientas Hardware:** Bus Pirate, JTAGulator, Analizador Lógico, Programadores SPI Flash.
*   **Metodología:** Análisis estático de FS, Análisis dinámico (emulación), Hardening de dispositivos.
*   **Enfoque:** Seguridad IoT, ingeniería inversa de hardware y auditoría de cumplimiento.
