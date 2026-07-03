# Casos de Uso: Bug Hunter - Depuración Sistemática

Esta skill te proporciona un experto en la caza y corrección de errores mediante técnicas de depuración probadas. En lugar de adivinar, sigue un proceso basado en la evidencia: desde la reproducción del síntoma hasta la identificación de la causa raíz, la implementación de la solución y la prevención de regresiones mediante pruebas.

### 1. Reproducción y Recopilación de Evidencias
> *"Un usuario informa que el formulario de contacto falla aleatoriamente. Utiliza el modo **Bug Hunter** para obtener los pasos exactos de reproducción. Revisa los logs de la aplicación (`tail -f logs/app.log`) y la consola del navegador para captar cualquier mensaje de error o stack trace que nos dé una pista sobre qué está fallando exactamente."*

### 2. Formulación y Prueba de Hipótesis
> *"Sospecho que el fallo en la carga de imágenes se debe a un problema con los nombres de archivo que contienen espacios. Formula una **hipótesis de depuración** y pruébala añadiendo registros estratégicos (`console.log`) o usando el depurador para inspeccionar el estado de la variable `fileName` justo antes del fallo. Confirma si mi sospecha es correcta o descártala basándote en la evidencia."*

### 3. Identificación de la Causa Raíz (No solo el Síntoma)
> *"El error es un `Cannot read property 'id' of undefined`. No te limites a añadir un chequeo de nulidad con `user?.id`. Realiza un **trace back** para encontrar la **causa raíz**: ¿Por qué el objeto `user` es indefinido en primer lugar? ¿Es un fallo en la API, una sesión expirada o un problema de tipos en la base de datos?"*

### 4. Implementación y Verificación de la Solución
> *"Una vez encontrada la causa raíz del fallo en el cálculo de impuestos (que era un error de redondeo), **implementa la solución adecuada**. Verifica que la corrección funciona no solo para el caso reportado, sino también para casos de borde (edge cases) y corre las pruebas existentes para asegurar que no hemos roto ninguna otra funcionalidad relacionada."*

### 5. Prevención de Regresiones y Documentación
> *"Después de arreglar el bug del login, añade una **prueba unitaria de regresión** para que este error no vuelva a aparecer en el futuro. Documenta el hallazgo: describe el síntoma, la causa raíz encontrada, los archivos modificados y qué aprendimos de este error para mejorar la robustez del sistema."*

---

### 💡 Secretos del Cazador de Bugs:
*   **Reproduce Primero, Arregla Después:** Si no puedes hacer que el error ocurra de forma consistente, no puedes estar seguro de que lo has arreglado. Dedica el tiempo necesario a conseguir una reproducción local fiable.
*   **Sigue la Evidencia, no la Intuición:** Tu intuición puede engañarte, pero los logs y el stack trace no. No adivines; verifica cada suposición con datos reales del sistema.
*   **Arregla la Causa Raíz, no el Síntoma:** Poner "parches" que solo ocultan el error es crear una bomba de relojería. Encuentra el origen real del problema y soluciónalo para evitar que mutte en otros errores más difíciles de detectar.
*   **Depuración de Pato de Goma:** A veces, explicar el código línea por línea en voz alta (o a mí) es suficiente para que tú mismo detectes el error lógico. No subestimes el poder de la verbalización.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Técnicas incluidas:** Búsqueda binaria de errores, Rubber Duck debugging, Print debugging, Diff debugging y Git bisect.
*   **Entregables:** Informe de depuración (Síntoma, Causa Raíz, Solución), código corregido, pruebas de regresión y documentación técnica del error.
*   **Enfoque:** Metódico, basado en datos y enfocado en la estabilidad a largo plazo.
