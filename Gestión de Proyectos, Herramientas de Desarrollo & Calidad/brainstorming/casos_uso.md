# Casos de Uso: Brainstorming Ideas Into Designs

Esta skill transforma ideas vagas en diseños y especificaciones validadas mediante un diálogo disciplinado y estructurado antes de comenzar cualquier implementación. Actúa como un facilitador de diseño y revisor senior para evitar implementaciones prematuras, suposiciones ocultas y soluciones desalineadas que puedan comprometer la robustez del sistema.

### 1. Transformación de Ideas en Especificaciones Claras
> *"Tengo una idea vaga para un 'sistema de notificaciones inteligentes'. No empieces a programar todavía; activa el modo **brainstorming**. Ayúdame a definir el propósito, los usuarios objetivo y los criterios de éxito mediante preguntas estructuradas (una a la vez). Asegúrate de que tengamos una comprensión compartida antes de proponer cualquier arquitectura."*

### 2. Definición de Requisitos No Funcionales y Suposiciones
> *"Para el nuevo motor de búsqueda interno, ayudame a definir los **requisitos no funcionales**. ¿Qué expectativas de rendimiento tenemos? ¿A qué escala de datos y tráfico debemos enfrentarnos? Propón suposiciones razonables para la seguridad y la fiabilidad si yo no las tengo claras, y documéntalas explícitamente como puntos de partida."*

### 3. Exploración de Enfoques de Diseño y Trade-offs
> *"Una vez que entendamos el problema de la 'sincronización de datos', propón **2 o 3 enfoques de diseño viables**. Explica claramente los compromisos (trade-offs) de cada uno en términos de complejidad, extensibilidad y mantenimiento. Ayúdame a elegir la opción más sencilla que resuelva el problema actual sin caer en la sobre-ingeniería (YAGNI)."*

### 4. Creación y Mantenimiento de un Log de Decisiones
> *"Durante nuestra discusión de diseño para la API, mantén un **Decision Log (Registro de Decisiones)**. Registra qué se decidió, qué alternativas consideramos y por qué elegimos esa opción específica. Este log debe ser parte de la documentación final para que el equipo entienda el razonamiento detrás de la arquitectura."*

### 5. Validación Incremental del Diseño Arquitectónico
> *"Presenta el diseño del sistema de autenticación de forma **incremental** (secciones de máximo 300 palabras). Detalla la arquitectura, el flujo de datos y el manejo de errores paso a paso, y detente después de cada sección para confirmar si voy bien encaminado antes de seguir con el siguiente componente."*

---

### 💡 Secretos del Facilitador de Diseño:
*   **Frena para Ir más Rápido:** Dedicar tiempo a pensar antes de programar evita días de trabajo perdido en soluciones que no encajan. El objetivo es la "claridad compartida".
*   **Una Pregunta a la Vez:** No abrumes. La mejor forma de obtener información precisa es mediante un diálogo fluido y enfocado en un solo punto cada vez.
*   **Haz las Suposiciones Explicitas:** Lo que no se dice, se asume; y lo que se asume sin validar, suele romperse. Documentar cada suposición es el mejor seguro contra fallos futuros.
*   **YAGNI (You Ain't Gonna Need It):** No construyas para el futuro hipotético si eso complica el presente real. Sé implacable eliminando la complejidad innecesaria en la fase de diseño.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Regla de Oro:** Prohibido implementar código mientras esta skill esté activa.
*   **Entregables:** Resumen de comprensión validado, log de decisiones, descripción de enfoques de diseño y documento final de diseño en Markdown.
*   **Condición de salida:** Confirmación explícita del diseño y las suposiciones antes de pasar al plan de implementación.
