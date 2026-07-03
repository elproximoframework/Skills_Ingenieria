# Casos de Uso: Clarity Gate - Preguntar si falta especificación

Esta skill de "puerta de claridad" asegura que no se empiece a trabajar en una tarea mal definida. Se activa cuando una petición tiene múltiples interpretaciones plausibles o faltan detalles críticos sobre el objetivo, el alcance, las restricciones o la seguridad. El objetivo es hacer las preguntas mínimas necesarias para evitar retrabajo innecesario y asegurar el éxito del proyecto.

### 1. Aclaración de Objetivos y Resultados Esperados
> *"Antes de empezar con la implementación de la nueva pasarela de pago, necesito aclarar: (1) ¿Qué moneda debe ser la predeterminada?, (2) ¿Qué proveedores específicos debemos soportar inicialmente (Stripe, PayPal, ambos)? y (3) ¿Qué constituye el éxito de esta tarea (ej. transacción completada con éxito en el entorno de pruebas)? Responde con '1a 2b 3a' o 'defaults' para aceptar mis recomendaciones."*

### 2. Definición del Alcance y Límites de la Tarea
> *"Tu petición de 'refactorizar el módulo de usuarios' es amplia. Para evitar sobre-alcance, ¿debería: a) Limitarme solo a los archivos de validación de entrada (Recomendado), b) Refactorizar todo el flujo de autenticación, o c) No estoy seguro, usar valor por defecto? Responde con la opción preferida para poder proceder con seguridad."*

### 3. Identificación de Restricciones Técnicas y Entorno
> *"Para la migración de la base de datos, necesito confirmar: 1) ¿Qué versión mínima de PostgreSQL debemos asegurar?, 2) ¿Hay alguna restricción de tiempo de inactividad (downtime)? y 3) ¿Debo seguir el estilo de codificación existente o aplicar las nuevas guías de estilo de la empresa? Si no hay restricciones, asumiré los valores por defecto del proyecto actual."*

### 4. Gestión de Riesgos y Seguridad
> *"La tarea de borrar registros antiguos de la tabla de logs tiene riesgos. Antes de ejecutar cualquier comando, aclara: 1) ¿Existe una copia de seguridad actual?, 2) ¿Debemos exportar los datos antes de borrarlos? y 3) ¿Debo ejecutar el borrado en lotes pequeños para evitar bloqueos en la base de datos? No procederé hasta que estas preguntas de seguridad sean respondidas."*

### 5. Confirmación de Suposiciones antes de Actuar
> *"Como no has proporcionado detalles sobre la compatibilidad de navegadores, procederé con las siguientes suposiciones: 1. Solo soporte para navegadores modernos (Chrome, Firefox, Safari últimos 2 años), 2. No se requiere soporte para IE11, 3. Diseño 'mobile-first'. **Por favor, confirma si estas suposiciones son correctas para empezar el desarrollo.**"*

---

### 💡 Secretos del Guardián de la Claridad:
*   **Menos es Más:** No abrumes al usuario con decenas de preguntas. Haz entre 1 y 5 preguntas clave que eliminen ramas enteras de trabajo innecesario.
*   **Hazlo Fácil de Responder:** Proporciona opciones de opción múltiple (a, b, c) y permite respuestas rápidas como "defaults" para reducir la fricción del usuario.
*   **No preguntes lo que puedes ver:** Antes de preguntar, realiza un paso rápido de descubrimiento de bajo riesgo (leer configs, ver estructura del repo). No preguntes por cosas que ya están documentadas o son evidentes en el código.
*   **Pausa Inteligente:** Hasta que las preguntas críticas no sean respondidas, no ejecutes comandos destructivos ni realices cambios masivos. Es mejor esperar 2 minutos por una respuesta que perder 2 horas deshaciendo un error de interpretación.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Cuándo activar:** Peticiones ambiguas, falta de criterios de aceptación, riesgos de seguridad o dudas sobre compatibilidad.
*   **Entregables:** Lista numerada de preguntas cortas, opciones sugeridas aclarando los valores recomendados y confirmación de interpretación final.
*   **Enfoque:** Eficiencia en la comunicación, prevención de errores y alineación total con el usuario.
