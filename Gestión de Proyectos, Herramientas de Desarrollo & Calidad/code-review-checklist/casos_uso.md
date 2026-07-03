# Casos de Uso: Code Review Checklist - Guía de Revisión de Código

Esta skill proporciona una lista de verificación sistemática para realizar revisiones de código exhaustivas. Cubre la funcionalidad, calidad del código, seguridad, rendimiento, pruebas y documentación, asegurando que nada se pase por alto y que el código mantenga la consistencia y excelencia técnica en todo el repositorio.

### 1. Revisión de Funcionalidad y Casos de Borde
> *"Activa el modo **Code Review Checklist** para revisar esta Pull Request. Verifica si el código resuelve el problema planteado, si se han manejado correctamente los casos de borde (edge cases) y si la gestión de errores es apropiada. Asegúrate de que no haya errores lógicos menores como el 'off-by-one' en los bucles."*

### 2. Auditoría de Seguridad y Protección de Datos
> *"Realiza una **revisión de seguridad** siguiendo la checklist. Comprueba que todas las entradas del usuario estén validadas, que se usen consultas parametrizadas para evitar inyecciones SQL y que no existan secretos (como claves de API) grabados en el código. Verifica también que el sistema de autenticación y autorización sea el correcto."*

### 3. Evaluación de Calidad del Código (Mantenibilidad)
> *"Analiza la **calidad del código** en los nuevos archivos. ¿Son los nombres descriptivos? ¿Tienen las funciones una única responsabilidad y un tamaño adecuado? Comprueba si se sigue el principio DRY (Don't Repeat Yourself) y si la estructura del código facilita su lectura y mantenimiento por otros desarrolladores."*

### 4. Verificación de Rendimiento y Optimización
> *"Busca posibles **problemas de rendimiento**. Identifica bucles innecesarios, accesos a base de datos no optimizados (como el problema de consultas N+1) o posibles fugas de memoria. Sugiere mejoras en el uso de la caché o algoritmos más eficientes si el volumen de datos esperado es alto."*

### 5. Validación de Pruebas y Cobertura
> *"Revisa la **estrategia de testing** de esta entrega. Asegúate de que el nuevo código tenga pruebas unitarias e integrales, que estas cubran escenarios de error y que todos los tests pasen correctamente. Verifica si la cobertura es adecuada y si las pruebas son realmente significativas y no solo de 'trámite'."*

---

### 💡 Secretos del Revisor Experto:
*   **Revisa Cambios Pequeños:** Las Pull Requests pequeñas son mucho más fáciles de revisar a fondo. Si una PR es demasiado grande, sugiere dividirla para asegurar que cada parte reciba la atención detallada que merece.
*   **Sé Constructivo, no Crítico:** El objetivo de la revisión es mejorar el código, no juzgar al autor. Sugiere mejoras con ejemplos específicos y explica el *porqué* una alternativa es mejor en términos de rendimiento o legibilidad.
*   **Mira el Cuadro Completo:** No te limites a las líneas cambiadas. Entiende cómo afectan esos cambios al resto del sistema y si existen posibles regresiones en funcionalidades que antes funcionaban bien.
*   **Documentación Viva:** Una revisión de código no está completa si no se actualiza la documentación relacionada. Comprueba si el README, los comentarios del código o la documentación de la API necesitan cambios tras la implementación.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Categorías de revisión:** Funcionalidad, Seguridad, Calidad, Rendimiento, Pruebas, Documentación y Git (mensajes de commit).
*   **Plantillas incluidas:** Formatos para solicitar cambios, hacer preguntas o elogiar el código bien escrito.
*   **Enfoque:** Excelencia técnica, prevención de errores y mejora continua del equipo.
