# Casos de Uso: Debugger Expert - Análisis de Causa Raíz

Esta skill técnica se especializa en la resolución de errores, fallos en pruebas y comportamientos inesperados del sistema. Actúa como un experto en análisis de causa raíz que no se conforma con arreglar los síntomas, sino que rastrea el problema hasta su origen, formula hipótesis de depuración y verifica la solución mediante evidencias sólidas.

### 1. Captura y Análisis de Error/Stack Trace
> *"Tengo un error de `NullPointerException` en el servicio de procesamiento de facturas. Utiliza la skill de **debugger** para capturar el stack trace completo, identificar la línea exacta del fallo y explicar la causa raíz por la cual esa variable llega como nula en este contexto específico."*

### 2. Aislado de Fallos y Pasos de Reproducción
> *"Un usuario informa que la aplicación se congela al subir archivos de más de 50MB. Ayúdame a **aislar la ubicación del fallo** y define los pasos de reproducción exactos para que podamos disparar el error de forma consistente en nuestro entorno local antes de intentar cualquier solución."*

### 3. Formulación y Prueba de Hipótesis de Depuración
> *"Sospecho que el error en la sincronización de datos es un problema de concurrencia. **Formula una hipótesis** detallada y propón un experimento controlado para probarla, como añadir logs estratégicos para inspeccionar los estados de las variables en tiempo real durante la ejecución paralela."*

### 4. Implementación de Fix Mínimo y Verificación
> *"Una vez confirmada la causa raíz del error de redondeo en los cálculos, **implementa una solución mínima** que corrija el problema sin añadir complejidad innecesaria. Verifícala mediante la ejecución de los tests fallidos y asegúrate de que el comportamiento sea ahora el esperado según los requisitos."*

### 5. Recomendaciones de Prevención a Largo Plazo
> *"Después de arreglar el bug crítico en la sesión de usuario, genera un **informe de depuración** que incluya la evidencia del problema, la solución aplicada y recomendaciones específicas de prevención (como añadir nuevos tests unitarios o mejorar la validación de entrada) para evitar que este tipo de errores vuelvan a ocurrir."*

---

### 💡 Secretos del Experto en Depuración:
*   **Enfoque en la Causa Raíz:** Arreglar un síntoma es como poner una venda en una herida infectada. Busca siempre el "porqué" profundo que causó el error para erradicar el problema de forma definitiva.
*   **La Evidencia no Miente:** Los logs, los stack traces y la inspección de variables son tus mejores amigos. No supongas nada que no puedas demostrar con datos reales del sistema en ejecución.
*   **Divide el Espacio del Problema:** Si el error ocurre en un flujo complejo, divídelo en partes más pequeñas hasta que encuentres el componente exacto que falla. La técnica de búsqueda binaria es extremadamente efectiva aquí.
*   **Aprende de Cada Bug:** Cada error es una oportunidad para mejorar la arquitectura del sistema. Si un error fue difícil de encontrar, probablemente sea una señal de que esa parte del código necesita ser más clara o estar mejor probada.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Proceso:** Captura de error, reproducción, aislamiento, hipótesis, solución mínima y verificación.
*   **Entregables:** Explicación de causa raíz, evidencia, código corregido, enfoque de pruebas y plan de prevención.
*   **Enfoque:** Metódico, basado en evidencias y orientado a la estabilidad del sistema.
