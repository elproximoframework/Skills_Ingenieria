# Casos de Uso: Astropy

Esta skill proporciona herramientas avanzadas para la investigación y el análisis de datos astronómicos y astrofísicos utilizando la librería core de Python, Astropy.

### 1. Transformación de Coordenadas Celestiales
> *"Convierte las coordenadas **RA=10.5°, Dec=41.2° (ICRS)** a coordenadas galácticas. Además, dime cuál sería su posición en el cielo (Alt/Az) si las observo desde **Madrid** hoy a las 23:00."*

### 2. Cálculos de Unidades y Constantes Físicas
> *"Convierte una distancia de **100 pársecs** a kilómetros. Después, calcula la luminosidad de una estrella si conozco su flujo radiante, asegurándote de que todas las unidades sean dimensionalmente consistentes."*

### 3. Procesamiento de Archivos FITS
> *"Lee el archivo `observacion.fits`, extrae la información del **encabezado (header)** para obtener el tiempo de exposición y el filtro utilizado. Luego, calcula la media y la mediana de los datos de la imagen en la primera extensión (HDU)."*

### 4. Cálculos Cosmológicos Avanzados
> *"Utilizando el modelo cosmológico **Planck18**, calcula la distancia de luminosidad y el tiempo de viaje de la luz (lookback time) para un objeto con un corrimiento al rojo de **z=2.5**."*

### 5. Gestión de Tablas y Catálogos
> *"Carga dos catálogos astronómicos en formato FITS. Realiza un **cross-matching** de sus coordenadas para encontrar objetos comunes que tengan una separación angular menor a 1 segundo de arco."*

---

### 💡 Consejos para la astronomía con Astropy:
*   **Uso de Unidades:** Trabaja siempre con objetos de tipo `Quantity` (multiplicando valores por `u.pc`, `u.km`, etc.). Esto evita errores de conversión y asegura que tus ecuaciones físicas sean correctas.
*   **Precisión Temporal:** Para astronomía de precisión, utiliza el módulo `Time` y especifica siempre la escala de tiempo (ej. **UTC, TT o TDB**) para evitar errores de varios segundos en los cálculos.
*   **Context Managers:** Cuando abras archivos FITS grandes, utiliza siempre `with fits.open(...) as hdul:` para asegurar que la memoria se gestione correctamente y el archivo se cierre al terminar.
*   **Cosmología:** Astropy incluye modelos preconfigurados como `Planck15`, `Planck18` y `WMAP9`. Asegúrate de mencionar cuál prefieres usar para tus cálculos de distancias universales.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito y de código abierto**.
*   **Librerías:** Requiere la instalación de `astropy` (vía `uv pip install astropy`).
*   **Dependencias:** Para visualización avanzada y lectura de formatos específicos, se recomienda instalar `astropy[all]`.
*   **Soporte:** Optimizado para cálculos científicos complejos, manejo de matrices con NumPy e integración con el ecosistema de investigación astronómica profesional.
