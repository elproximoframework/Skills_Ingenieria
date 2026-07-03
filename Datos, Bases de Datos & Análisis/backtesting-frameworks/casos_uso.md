# Casos de Uso: Backtesting Frameworks

Esta skill permite construir sistemas de backtesting robustos y profesionales para validar estrategias de inversión y trading, evitando errores comunes como el sesgo de supervivencia o el sesgo de anticipación (look-ahead bias).

### 1. Validación de Estrategias de Trading
> *"Diseña un sistema de backtesting para una estrategia de **cruce de medias móviles (SMA)** en el par EUR/USD. Asegúrate de incluir costes de transacción, deslizamiento (slippage) y utiliza datos históricos de los últimos 5 años."*

### 2. Análisis de Robustez y Walk-Forward
> *"Implementa un análisis de **Walk-Forward** para mi estrategia actual. Quiero dividir los datos en periodos de entrenamiento y validación para verificar si los parámetros que funcionan en el pasado siguen siendo efectivos en ventanas de tiempo posteriores."*

### 3. Simulación de Costes Reales
> *"Modifica mi script de backtesting para que simule con precisión las **comisiones del bróker** (0.1% por operación) y el impacto del spread en la ejecución de órdenes de mercado. Dime cuánto afecta esto a la rentabilidad final."*

### 4. Gestión de Sesgos de Datos
> *"Ayúdame a limpiar mi dataset de acciones históricas para evitar el **sesgo de supervivencia**. Asegúrate de que las empresas que quebraron o fueron deslistadas durante el periodo de estudio sigan formando parte del backtest para no inflar los resultados."*

### 5. Evaluación de Métricas de Riesgo
> *"Genera un informe completo de rendimiento basado en el backtest. Necesito ver el **Ratio de Sharpe**, el Drawdown máximo (MDD), el factor de beneficio y la curva de equidad (equity curve) detallada."*

---

### 💡 Consejos para un backtesting fiable:
*   **No es Garantía:** Un backtest positivo no garantiza ganancias futuras. El mercado es dinámico y los patrones del pasado pueden no repetirse.
*   **Evita el Overfitting:** No optimices demasiado los parámetros para que se ajusten perfectamente al pasado, ya que esto suele fallar en el trading real (curva ajustada).
*   **Datos de Calidad:** La fiabilidad del backtest depende totalmente de la calidad de los datos históricos (punto en el tiempo, sin ajustes retroactivos).
*   **Event-Driven:** Para sistemas complejos, prefiere motores de backtesting basados en eventos en lugar de vectorizados para simular mejor el paso del tiempo y la ejecución de órdenes.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Gratuito**. Esta skill es una guía arquitectónica y de implementación.
*   **Librerías Recomendadas:** Backtrader, Zipline (si es compatible), o scripts personalizados en Python con Pandas/NumPy.
*   **Documentación Adicional:** Consulta el archivo `resources/implementation-playbook.md` dentro de la carpeta de la skill para ver patrones de código específicos y ejemplos detallados.
*   **Importante:** Esta herramienta NO proporciona consejos de inversión ni garantiza resultados financieros.
