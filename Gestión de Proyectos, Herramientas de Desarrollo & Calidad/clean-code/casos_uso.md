# Casos de Uso: Clean Code (Principios de Uncle Bob)

Esta skill encarna los principios de "Clean Code" de Robert C. Martin (Uncle Bob). Su objetivo es transformar el "código que funciona" en "código limpio": aquel que es fácil de leer, mantener y mejorar por cualquier desarrollador. Cubre desde el nombrado de variables hasta la gestión de errores y el diseño de clases, basándose en la excelencia técnica y la profesionalidad.

### 1. Refactorización para Nombres Significativos
> *"Revisa este módulo y aplica el principio de **Nombres Significativos**. Cambia las variables genéricas como `d`, `list1` o `data` por nombres que revelen su intención, como `elapsedTimeInDays`, `activeAccounts` o `customerProfile`. Asegúrate de que los nombres de las clases sean sustantivos y los de los métodos sean verbos claros."*

### 2. Optimización de Funciones (Hacer una Sola Cosa)
> *"Analiza esta función de 100 líneas. Redúcela aplicando la **Regla de Pequeñez**: divide la lógica en funciones más cortas que hagan exactamente una sola cosa y tengan un solo nivel de abstracción. Intenta que cada función no tenga más de 20 líneas y que el número de argumentos sea mínimo (preferiblemente 0 o 1)."*

### 3. Eliminación de Comentarios Innecesarios
> *"En lugar de comentar este código complejo, **reescríbelo para que se explique por sí mismo**. Convierte bloques de lógica oscura en métodos con nombres descriptivos. Recuerda la máxima: 'No comentes código malo, reescríbelo'. Solo deja comentarios que sean informativos (como explicaciones de regex), legales o TODOs necesarios."*

### 4. Gestión Limpia de Errores (Excepciones vs. Null)
> *"Refactoriza el manejo de errores en esta capa de servicios. Sustituye los códigos de retorno por **Excepciones** para mantener limpia la lógica de negocio. Aplica la regla de 'No retornar Null' ni 'Pasar Null' para evitar errores inesperados y eliminar la necesidad de comprobaciones constantes de nulidad por parte del llamador."*

### 5. Aplicación de TDD y Principios F.I.R.S.T.
> *"Guíame en la creación de una nueva funcionalidad siguiendo las **Leyes de TDD**. No escribas código de producción hasta que tengamos una prueba unitaria que falle. Asegúrate de que nuestras pruebas sigan los principios F.I.R.S.T.: Rápidas, Independientes, Repetibles, Auto-validadas y Oportunas."*

---

### 💡 Secretos del Código Limpio:
*   **Lee como una Narrativa:** El código debe leerse de arriba abajo como un artículo de periódico. Los conceptos de alto nivel deben estar al principio y los detalles de implementación al final (Regla del Stepdown).
*   **La Ley de Demeter:** Un módulo no debe conocer los detalles internos de los objetos que manipula. Evita las cadenas largas de llamadas como `a.getB().getC().doSomething()`; esto reduce el acoplamiento y la fragilidad.
*   **Responsabilidad Única (SRP):** Tanto las funciones como las clases deben tener una sola razón para cambiar. Si una clase hace demasiadas cosas, divídela. La cohesión alta es la clave de la mantenibilidad.
*   **Huela el Código (Code Smells):** Aprende a identificar la "rigidez" (difícil de cambiar), la "fragilidad" (se rompe en muchos sitios al tocar uno) y la "viscosidad" (es más fácil hacer las cosas mal que bien). Si el código huele mal, es hora de limpiar.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Filosofía:** "El código es limpio si puede ser leído y mejorado por un desarrollador distinto al autor original".
*   **Checklist incluido:** Verificación de tamaño de funciones, nombrado, comentarios, argumentos y pruebas.
*   **Enfoque:** Calidad suprema, legibilidad y reducción sistemática de la deuda técnica.
