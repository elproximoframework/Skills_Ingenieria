# Casos de Uso: A/B Test Setup

Esta skill proporciona una guía estructurada y rigurosa para configurar pruebas A/B. Establece "puertas de control" obligatorias para la hipótesis, las métricas y la preparación de la ejecución, asegurando que cada prueba sea estadísticamente válida, segura y proporcione aprendizajes reales antes de realizar cualquier cambio de código.

### 1. Definición y Bloqueo de Hipótesis (Hard Gate)
> *"Tengo la sospecha de que cambiar el color del botón de 'Comprar' aumentará las conversiones. Ayúdame a **formalizar esta hipótesis** siguiendo el checklist de calidad: define la audiencia objetivo, la métrica principal, la dirección esperada del efecto y el Efecto Mínimo Detectable (MDE). No avances hasta que confirmemos que esta es la hipótesis final."*

### 2. Selección del Tipo de Prueba y Diseño
> *"Quiero probar tres variaciones diferentes de mi página de precios. Basándote en mi volumen de tráfico actual, recomiéndame si debo realizar un **test A/B estándar**, un test A/B/n o si mi tráfico justifica un test multivariante (MVT). Explica las ventajas y riesgos de cada enfoque para este caso específico."*

### 3. Definición de Métricas y Guardrails
> *"Para mi próximo experimento, define la **métrica principal** que determinará el éxito. Además, identifica métricas secundarias para dar contexto (como el tiempo en página) y, lo más importante, establece 'métricas de guarda' (guardrail metrics) que no deben degradarse, como la tasa de cancelaciones, para detener el test si los resultados son perjudiciales."*

### 4. Cálculo de Tamaño de Muestra y Duración
> *"Dada nuestra tasa de conversión actual del 5% y un tráfico de 2,000 usuarios diarios, calcula el **tamaño de muestra necesario** para detectar una mejora del 10% (MDE) con un nivel de confianza del 95% y una potencia estadística del 80%. Estima cuántos días deberá durar el test para obtener resultados concluyentes."*

### 5. Análisis de Resultados e Interpretación Disciplinada
> *"El test ha terminado. Ayúdame a **interpretar los resultados** sin caer en sesgos. Analiza si la mejora en la métrica principal es estadísticamente significativa, verifica que las métricas de guarda se hayan mantenido estables y ayúdame a decidir si debemos proceder con el despliegue a toda la base de usuarios o si el resultado es inconcluso."*

---

### 💡 Secretos para un A/B testing riguroso:
*   **No "Espíes" los Resultados:** Evita tomar decisiones basadas en resultados parciales que parecen buenos antes de completar el tamaño de muestra calculado. Hacerlo invalida la potencia estadística del test.
*   **Una Sola Hipótesis:** No intentes probar cinco cambios a la vez. Si mezclas cambios de diseño, copy y precio, nunca sabrás cuál fue el responsable real del cambio en el comportamiento del usuario.
*   **Aprender sobre Ganar:** Un test A/B fallido no es tiempo perdido si la hipótesis estaba bien diseñada. El aprendizaje sobre qué NO funciona es tan valioso para el producto como una victoria.
*   **Métricas de Guarda:** Son tu seguro de vida. A veces una variante aumenta las ventas pero destruye el margen de beneficio o aumenta drásticamente los tickets de soporte. Si una métrica de guarda falla, no despliegues, incluso si la métrica principal "ganó".

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Prerrequisitos:** Problema de usuario claro, acceso a analíticas, estimación de tráfico.
*   **Métricas:** Primaria (obligatoria), Secundarias, Guardrails.
*   **Rigor Estadístico:** Confianza (95%), Potencia (80%), MDE y Tamaño de Muestra.
*   **Salida:** Hipótesis bloqueada, plan de métricas, estimación de duración y registro final de aprendizajes.
