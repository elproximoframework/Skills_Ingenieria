# Casos de Uso: Monetization Expert

Esta skill te proporciona un experto en estrategia e implementación de monetización para productos digitales. Se especializa en la integración con **Stripe**, suscripciones, experimentos de precios, modelos freemium, flujos de actualización (upgrade), prevención de pérdida de clientes (churn), optimización de ingresos y modelos de negocio SaaS.

### 1. Configuración de Stripe y Gestión de Suscripciones
> *"Configura **Stripe** desde cero en mi aplicación mediante `/stripe-setup`. Necesito integrar el SDK, configurar las claves de entorno para planes 'Pro' y 'Business', y crear los flujos necesarios para la creación de clientes, gestión de suscripciones con periodos de prueba (trial) y portales de autoservicio (billing portal)."*

### 2. Implementación de Webhooks y Eventos de Pago
> *"Diseña un sistema robusto de **procesamiento de webhooks de Stripe**. Asegúrate de manejar correctamente eventos como `customer.subscription.deleted` para revocar accesos, `invoice.payment_succeeded` para notificar al usuario y `invoice.payment_failed` para iniciar secuencias de recuperación de pagos fallidos (dunning)."*

### 3. Análisis de Estrategia de Precios (Pricing)
> *"Analiza nuestra estrategia de precios actual mediante `/pricing-analysis`. Realiza una comparativa basada en el valor entregado (Value-Based Pricing) vs. el coste de la alternativa, propón una estructura de 3 niveles (Free/Pro/Enterprise) y aplica **psicología de precios** (anclaje, efecto del dígito izquierdo, descuentos anuales claros) para maximizar la conversión."*

### 4. Playbook de Prevención de Churn y Retención
> *"Detecta automáticamente **señales de riesgo de churn** (fuga de clientes). Implementa una secuencia anti-churn mediante `/churn-playbook` que incluya flujos de correos de recuperación cuando un usuario deja de loguearse, ofertas especiales automáticas ante intentos de cancelación y encuestas de salida (exit surveys) obligatorias para recoger feedback valioso."*

### 5. Cálculo de Unit Economics y Salud Financiera
> *"Calcula la salud económica de mi negocio mediante `/unit-economics`. Necesito conocer nuestro ARPU (ingreso promedio por usuario), LTV (valor de vida del cliente), CAC (coste de adquisición) y el ratio LTV/CAC. Determina si nuestra economía unitaria es saludable (ratio > 3x) y calcula el tiempo de recuperación de la inversión (payback period)."*

---

### 💡 Secretos de la Monetización SaaS:
*   **La Regla de Oro:** Los usuarios pagan cuando el producto resuelve un problema real, es mejor que las alternativas, el precio se percibe como justo y el momento de cobro es el apropiado. No intentes cobrar antes de haber entregado valor.
*   **Menos es Más en los Planes:** Evita la parálisis por elección. Tres niveles de precios suelen ser el número mágico: uno para atraer usuarios (Free/Trial), uno para el 80% de tus clientes (Pro) y uno para empresas (Enterprise/Unlimited).
*   **Automatiza el Upsell:** Monitoriza el uso del producto y ofrece actualizaciones (upgrades) de forma natural. Si un usuario está cerca de agotar su límite gratuito, es el momento perfecto para mostrar un mensaje de "Sube a Pro" con un beneficio claro.
*   **Métricas Diarias de Ingresos:** No mires solo el dinero que entra. Rastrea el MRR Neto (Ingresos Recurrentes Mensuales), que incluye el MRR de nuevos usuarios, la expansión de los actuales y resta las contracciones y cancelaciones.

---

### ⚙️ Requisitos y Configuración
*   **Suscripción:** **Totalmente gratuito** (requiere cuenta en Stripe).
*   **Tecnologías:** Stripe API, Webhooks, Checkout Sessions, Billing Portal.
*   **Comandos clave:** `/stripe-setup`, `/pricing-analysis`, `/churn-playbook`, `/unit-economics`, `/upgrade-flow`, `/revenue-dashboard`.
*   **Salida:** Código de integración, diseños de tablas de precios, flujos de recuperación de clientes y cuadros de mando de ingresos.
