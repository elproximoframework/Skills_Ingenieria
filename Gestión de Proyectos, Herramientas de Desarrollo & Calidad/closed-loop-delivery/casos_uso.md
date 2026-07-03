# Casos de Uso: Closed-Loop Delivery - Entrega de Ciclo Cerrado

Esta skill asegura que cada tarea de codificación se complete de principio a fin, validando el resultado contra criterios de aceptación (DoD) explícitos. No se detiene cuando el código se cambia, sino cuando se demuestra con evidencias que funciona en el entorno de destino, cubriendo la implementación, las pruebas, la resolución de comentarios en PRs y la verificación en tiempo de ejecución.

### 1. Entrega Basada en Definición de Hecho (DoD)
> *"No consideres esta tarea terminada solo con el cambio de código. Aplica el **Closed-Loop Delivery**: define los criterios de aceptación (DoD), como por ejemplo 'el endpoint de registro debe devolver un 201 y crear un registro en la base de datos de desarrollo'. Solo informa como 'Hecho' cuando todos los checks del DoD pasen con evidencias reales de logs o pruebas."*

### 2. Gestión Automatizada de Ciclos de Revisión de PR
> *"He abierto una Pull Request. Activa el modo de **ciclo cerrado** para monitorizar y resolver los comentarios de revisión. En lugar de esperar a que yo te lo pida, utiliza la política de ventanas de tiempo (3m, 6m, 10m) para agrupar los comentarios de los revisores, corrígelos en lotes, vuelve a pasar las pruebas y notifícame cuando la PR esté lista para el merge conforme al DoD."*

### 3. Verificación en Tiempo de Ejecución (Runtime Verification)
> *"Para la corrección de este bug en la pasarela de pagos, no bastan las pruebas unitarias. Realiza un **despliegue en desarrollo** y verifica el comportamiento real mediante una llamada a la API. Muéstrame las líneas clave de los logs o la respuesta del servidor que prueben que el error ha desaparecido y que el sistema se comporta según lo esperado antes de cerrar la tarea."*

### 4. Resolución de Bloqueos y Reporte de Escalada
> *"Si después de 2 rondas de intentos no logramos que el test de integración pase debido a una dependencia externa, detén el proceso y genera un **informe de escalada conciso**. Detalla qué criterios del DoD pasaron, cuáles fallaron con evidencias de los comandos ejecutados y dime exactamente qué decisión mínima necesito tomar yo para desbloquearte."*

---

### 💡 Secretos de la Entrega de Ciclo Cerrado:
*   **La Evidencia es el Rey:** Nunca digas que algo está "hecho" sin mostrar el comando que corriste y el resultado que obtuviste. La confianza se construye con pruebas verificables, no con promesas.
*   **Ahorra Interrupciones:** El objetivo es reducir tu carga cognitiva. Una vez que definimos el objetivo y el DoD, yo me encargo de las iteraciones de prueba y error, el despliegue y la verificación sin que tengas que guiarme paso a paso.
*   **Divide y Vencerás:** Convierte peticiones vagas en criterios de aceptación específicos y testeables. Si el DoD es claro, la ejecución será mucho más fluida y el resultado será exactamente el que esperas.
*   **Puerta de Calidad:** Si una tarea no tiene criterios de éxito claros, los propondré. Trabajar sin un "norte" de calidad es la forma más rápida de introducir errores y desperdiciar recursos.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Entorno predeterminado:** `dev`.
*   **Límites de iteración:** 2 rondas por defecto antes de escalar.
*   **Entregables:** Checklist de criterios de aceptación (pass/fail), comandos/tests ejecutados, evidencias de runtime y estado detallado de la tarea.
*   **Enfoque:** Responsabilidad total del ciclo de vida de la tarea, desde el diseño hasta la verificación final.
