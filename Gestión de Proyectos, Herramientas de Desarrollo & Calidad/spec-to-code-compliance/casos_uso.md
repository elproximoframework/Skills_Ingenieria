# Casos de Uso: Spec-to-Code Compliance Checker - Auditoría de Blockchain

Esta skill de nivel sénior está diseñada para auditores de blockchain y protocolos distribuidos. Su objetivo es verificar que un código implemente **exactamente** lo que especifica la documentación (whitepapers, documentos de diseño, notas técnicas), identificando brechas, comportamientos no documentados y divergencias matemáticas o de seguridad. Es un proceso determinista, basado en evidencias y libre de especulaciones.

### 1. Auditoría de Smart Contracts contra Whitepapers
> *"Utiliza el **spec-to-code-compliance** para verificar si el código de este protocolo de liquidez implementa fielmente las fórmulas matemáticas y los incentivos económicos descritos en su whitepaper. Realiza un análisis línea por línea para asegurar que cada invariante de seguridad mencionada en la documentación esté correctamente aplicada en el código."*

### 2. Detección de Brechas entre Especificación e Implementación
> *"Compara el documento de diseño de este puente (bridge) cross-chain con la implementación actual en Solidity. Identifica **brechas de cumplimiento**: ¿Hay promesas en el spec que no se han codificado? ¿Existen rutas de código no documentadas que podrían representar riesgos de seguridad o vectores de ataque no previstos?"*

### 3. Normalización y Descubrimiento de Corpus Documental
> *"Identifica todas las fuentes de documentación relevantes (READMEs, notas en Notion, transcripciones de reuniones) y crea un **spec_corpus** normalizado. Extrae la intención del protocolo (Spec-IR), incluyendo actores, boundaries de confianza, precondiciones y estados de la máquina para tener una base sólida de comparación."*

### 4. Clasificación de Divergencias por Severidad (Crítica a Baja)
> *"Analiza las divergencias encontradas en la lógica de gobernanza. Clasifica como **CRÍTICO** si el código permite una acción que el spec prohíbe explícitamente, o como **ALTO** si hay una implementación parcial que compromete el control de acceso. Proporciona razonamientos de explotabilidad y recomendaciones técnicas de remediación para cada hallazgo."*

### 5. Generación de Informes de Cumplimiento de Grado de Auditoría
> *"Genera el **Informe Final de Cumplimiento**. Debe incluir el resumen ejecutivo, la matriz completa de alineación (Spec → Código → Estado) y el detalle de todas las inconsistencias encontradas. Asegúrate de citar números de línea exactos del código y secciones numeradas de la documentación para cada evidencia presentada."*

---

### 💡 Secretos del Auditor de Cumplimiento:
*   **Acepta la Ambigüedad, Nunca Infieras:** Si un comportamiento no está en el spec, el código es "no documentado". Si la documentación es confusa, clasifícala como "ambigua". Nunca intentes adivinar la intención original; cíñete a lo que está escrito y codificado.
*   **Análisis Bloque a Bloque:** Una auditoría profesional no mira el código de forma superficial. Debes extraer los efectos secundarios, los conjuntos de lectura/escritura y las jerarquías de autorización de cada función para crear un mapa semántico (Code-IR) preciso.
*   **Cero Hallucinaciones:** Cada afirmación en tu reporte debe estar respaldada por una cita textual de la documentación o una referencia a líneas de código específicas. La trazabilidad es lo que da credibilidad a la auditoría.
*   **La Diferencia está en el Detalle:** Divergencias menores en el redondeo matemático o en el orden de las operaciones pueden tener impactos económicos masivos en protocolos descentralizados. Sé pedante, literal y exhaustivo en tus comparaciones.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito**.
*   **Fases del flujo:** Descubrimiento, Normalización, Spec-IR, Code-IR, Alignment-IR, Clasificación y Reporte de Auditoría.
*   **Áreas de análisis:** Invariantes, fórmulas matemáticas, flujos de estado, modelos de confianza y privilegios de acceso.
*   **Enfoque:** Determinismo técnico, trazabilidad de evidencias y reporte detallado de riesgos.
