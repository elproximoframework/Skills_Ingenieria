# Casos de Uso: Environment Setup Guide - Configuración del Entorno de Desarrollo

Esta skill guía a los desarrolladores a través de la configuración completa de sus entornos de desarrollo desde cero. Proporciona instrucciones paso a paso para la instalación de herramientas, configuración de dependencias, gestión de variables de entorno y verificación final, asegurando que el equipo esté listo para programar en el menor tiempo posible y con la mayor consistencia entre máquinas.

### 1. Configuración Inicial de Proyectos y Onboarding
> *"Ayúdame a configurar el **entorno de desarrollo** para mi nuevo proyecto de Node.js y React. Identifica los requisitos necesarios (Node v20+, PostgreSQL, Git), proporciona instrucciones de instalación para Windows utilizando Chocolatey y guía al nuevo miembro del equipo a través del proceso de clonado del repositorio e instalación de dependencias."*

### 2. Gestión de Entornos Virtuales y Versiones
> *"Configura un **entorno virtual de Python 3.11** para este proyecto. Utiliza `pyenv` para asegurar que todo el equipo use la misma versión exacta de Python, crea el entorno venv, actívalo e instala todas las dependencias listadas en el archivo `requirements.txt`. Verifica que `pip` esté actualizado para evitar conflictos de instalación."*

### 3. Implementación de Contenedores con Docker
> *"Prepara un **entorno de desarrollo basado en Docker**. Crea el archivo `docker-compose.yml` necesario para levantar los servicios de aplicación y base de datos, configura las conexiones entre ellos y verifica que los contenedores se ejecuten correctamente con los volúmenes de datos montados para permitir el desarrollo en tiempo real."*

### 4. Configuración de Variables de Entorno y Secretos
> *"Guíame en la configuración de las **variables de entorno (.env)** del proyecto. Crea un archivo `.env.example` con todas las claves necesarias pero con valores vacíos para que los desarrolladores sepan qué configurar (ej. `API_KEY`, `DATABASE_URL`). Asegúrate de que el archivo `.env` real esté correctamente incluido en el `.gitignore` para prevenir fugas de secretos."*

### 5. Automatización del Setup mediante Scripts
> *"Crea un script de automatización `setup.sh` (o `setup.ps1` para Windows) que realice todas las comprobaciones de requisitos previos, instale las dependencias de npm, cree el archivo de configuración inicial y ejecute las migraciones de la base de datos de forma automática, dejando el sistema listo para usar con un solo comando."*

---

### 💡 Secretos de una Configuración Exitosa:
*   **Documenta Todo:** No asumas que las herramientas básicas están instaladas. Incluye siempre una sección de requisitos previos y pasos de verificación claros (ej. `node --version`) para confirmar que la instalación fue exitosa.
*   **Usa Gestores de Versiones:** Evita instalar lenguajes de forma global. Utiliza herramientas como `nvm` para Node o `pyenv` para Python para permitir que diferentes proyectos convivan con diferentes versiones en la misma máquina sin conflictos.
*   **Aísla tus Dependencias:** Siempre que sea posible, prefiere entornos locales o virtuales (como `venv` en Python) o contenedores (Docker). Esto garantiza que el proyecto "siempre funcione" sin importar la configuración global del sistema operativo.
*   **Prueba en un Sistema Limpio:** Las mejores guías de setup son las que se prueban en máquinas recién formateadas. Esto ayuda a identificar dependencias "ocultas" que el desarrollador original ya tenía instaladas pero que un nuevo integrante no tendrá.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Plataformas soportadas:** macOS (Homebrew), Linux (apt/yum), Windows (Chocolatey/Scoop).
*   **Herramientas integradas:** nvm, pyenv, Docker, Git, VS Code configuration, env management.
*   **Enfoque:** Consistencia, rapidez de onboarding y eliminación de errores por "divergencia de entorno".
