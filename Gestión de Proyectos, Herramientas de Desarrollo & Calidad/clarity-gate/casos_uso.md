# Casos de Uso: Clarity Gate - Verificación de Calidad Epistémica para RAG

Esta skill es un sistema de verificación previo a la ingesta que asegura la calidad epistémica de los documentos antes de que entren en bases de conocimientos RAG (Retrieval-Augmented Generation). Su objetivo es evitar alucinaciones asegurando que las suposiciones no se confundan con hechos, produciendo documentos con "puerta de claridad" (CGD) y validando archivos de "Fuente de Verdad" (SOT).

### 1. Verificación Pre-Ingesta en Sistemas RAG
> *"Antes de subir estos manuales técnicos a nuestro sistema RAG, pásalos por el **Clarity Gate**. Asegúrate de que no haya alucinaciones potenciales, verifica que las estimaciones estén marcadas como tales (ej. 'proyectado', 'estimado') y genera una versión `.cgd.md` que cumpla con la especificación de formato v2.1."*

### 2. Detección de Afirmaciones no Validadas e Hipótesis
> *"Revisa este documento de arquitectura en busca de **riesgos epistémicos**. Identifica afirmaciones categóricas que parezcan hechos pero que en realidad sean hipótesis (ej. 'el sistema escala linealmente') y obliga a añadir marcadores de incertidumbre o condiciones de asunción (ej. '[asumiendo <1000 usuarios concurrentes]')."*

### 3. Validación de Fuente de Verdad (SOT Verify)
> *"Valida este archivo de **Fuente de Verdad (SOT)**. Comprueba que la sección `## Verified Claims` sea correcta, que no falten columnas obligatorias (Claim, Value, Source, Verified) y que las fechas de verificación sean consistentes. Aplica los códigos de error E-TB* para asegurar la integridad estructural del documento."*

### 4. Ciclo de Verificación HITL (Human-In-The-Loop)
> *"Inicia un ciclo de verificación **HITL** para este reporte financiero. Identifica las afirmaciones que requieren confirmación humana (Ronda B) y aquellas derivadas de fuentes ya conocidas (Ronda A). Genera una lista clara para que un humano valide los datos específicos antes de declarar el documento como 'CLEAR' y apto para su ingesta."*

### 5. Generación de Hashes de Integridad y IDs de Reclamación
> *"Utiliza los scripts integrados de Clarity Gate para calcular el **hash SHA-256** del documento canónico y generar IDs deterministas para cada una de las reclamaciones (claims) identificadas. Esto nos permitirá rastrear la veracidad de cada dato individual a través de diferentes versiones del documento."*

---

### 💡 Secretos del Clarity Gate:
*   **Forma vs. Verdad:** Clarity Gate verifica la *forma* epistémica del documento, no la verdad absoluta. Obliga a que si algo es incierto, se escriba como incierto. El objetivo es que la IA que lea el documento en el futuro no se "sobre-confíe" en datos que no han sido probados.
*   **Detección vs. Cumplimiento:** Mientras que otras herramientas detectan la incertidumbre, Clarity Gate la *impone* donde es necesaria. Si una afirmación de futuro no tiene un marcador de "esperado" o "proyectado", el documento no pasará la puerta de claridad.
*   **Suministro de Evidencias:** Cada dato verificado debe tener una fuente. Evita fuentes vagas como "informes de la industria" o "TBD". Una fuente válida debe ser accionable y localizable (ej. "Plan de Q3, página 12").
*   **Bloques de Exclusión:** Si una parte del documento no puede ser validada (ej. código legacy sin documentación), utiliza los bloques de exclusión. Esto avisará a los sistemas RAG que esa sección NO es segura para su ingesta, protegiendo la calidad de las respuestas de la IA.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Formatos soportados:** `.cgd.md` (Clarity-Gated Documents) y archivos SOT.
*   **9 Puntos de Verificación:** Desde etiquetado de hipótesis hasta coherencia temporal y reclamaciones verificables externamente.
*   **Enfoque:** Calidad de datos, prevención de alucinaciones en IA y rigor documental.
