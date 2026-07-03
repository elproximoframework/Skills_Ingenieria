# Casos de Uso: Alpha Vantage

Esta skill permite acceder a datos del mercado financiero global en tiempo real e históricos, incluyendo acciones, divisas (Forex), criptomonedas, indicadores económicos y más de 50 indicadores técnicos.

### 1. Consulta de Precios de Acciones (Real-time)
> *"Dame la cotización actual de las acciones de **Apple (AAPL)** y **Tesla (TSLA)**. Incluye el precio de cierre, el volumen de negociación y el cambio porcentual de hoy."*

### 2. Análisis de Fundamentos de Empresa
> *"Obtén los datos fundamentales de **Microsoft (MSFT)**. Quiero ver su capitalización de mercado, el ratio PER (Price-to-Earnings) y un resumen de su balance de situación más reciente."*

### 3. Seguimiento de Criptomonedas y Forex
> *"¿Cuál es el tipo de cambio actual de **BTC a USD**? También, dime el precio diario de cierre del **EUR/USD** durante la última semana."*

### 4. Indicadores Económicos Globales
> *"Extrae los datos del **PIB (Real GDP)** de Estados Unidos de forma anual y muéstrame también la tasa de desempleo actual según los últimos indicadores disponibles."*

### 5. Análisis Técnico con Indicadores
> *"Calcula el **RSI (Relative Strength Index)** de 14 días para las acciones de **Amazon (AMZN)** con intervalo diario. Dime si el valor actual indica que la acción está sobrecomprada o sobrevendida."*

---

### 💡 Consejos para el uso de Alpha Vantage:
*   **Límites de Uso:** El plan gratuito tiene una cuota diaria (actualmente 25 peticiones/día). Si necesitas realizar análisis masivos, es mejor procesar los datos de forma espaciada.
*   **Ajuste por Splits:** Para series históricas de precios, utiliza el parámetro `adjusted=true` para que los datos reflejen correctamente las divisiones de acciones (splits) y dividendos.
*   **Formatos:** Los datos se devuelven en formato JSON por defecto, lo que facilita su procesamiento con Python o su visualización en tablas. Pídeme que formatee los datos como una tabla para una mejor lectura.
*   **Símbolos:** Asegúrate de usar los tickers de bolsa correctos (ej. `AAPL` para Apple, `IBEX35` para el índice español si está disponible, etc.).

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** Requiere una **API Key gratuita** que puedes obtener en [alphavantage.co](https://www.alphavantage.co/support/#api-key).
*   **Configuración:** La API Key debe configurarse como una variable de entorno llamada `ALPHAVANTAGE_API_KEY`.
*   **Librerías:** Utiliza las librerías `requests` y `pandas` de Python para realizar las peticiones y el análisis de datos de forma eficiente.
*   **Velocidad:** En el plan gratuito, se recomienda añadir un pequeño retraso (`time.sleep(0.5)`) entre peticiones para evitar errores de tipo 429 (Rate Limit).
