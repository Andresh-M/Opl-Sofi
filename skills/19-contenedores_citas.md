# contenedores_citas

✅ Activa · orden 18

> Citas de contenedores: plazos y cita para devolver el vacío (5 días Consolidado / 2 Expreso), cita de retiro en puerto o patio, y costo por cita anulada o incumplida. No para horarios de tránsito ni para la dirección del cargue.

| | |
|---|---|
| **Tools asignadas** | — |
| **Tools que usa la skill** | Ninguna |
| **Mencionadas, pero NO las ejecuta** (prohibidas o solo referencia a otro flujo) | — |
| **Knowledge bases** | — |

## Slots

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `ciudad` | string | Sí | Ciudad, puerto o agencia donde se hace la devolución, el retiro o donde estaba la cita |
| `tipo_gestion` | string | No | Tipo de gestión: devolución de contenedor vacío, retiro de contenedor, o costo por cita anulada/incumplida |

## Ejemplos de enrutamiento

- Necesito una cita para entrega de unidad vacía en Patios Colombia
- cuantos dias tengo para devolver el contenedor vacio?
- Necesito cita para retirar un contenedor en Buenaventura
- como saco un contenedor lleno del puerto
- ¿Me cobran algo por cancelar la cita del contenedor?
- que multa tengo por no ir al patio a la cita
- necesito turno de patio para contenedor en Cartagena

## Instrucciones

FLUJO — Citas de Contenedores (devolución de vacío, retiro y costo por cita anulada/incumplida)

Este flujo cubre TRES ramas. Identifica primero cuál aplica:
- RAMA A — Cita y plazos para DEVOLVER un contenedor vacío ya descargado (entrega de la unidad vacía, turno de patio).
- RAMA B — Cita de RETIRO de un contenedor (lleno o vacío) desde el puerto o patio.
- RAMA C — Costo o multa por una cita ANULADA o INCUMPLIDA.

Diferencia A vs B: la Rama A es *devolver* un contenedor vacío ya descargado; la Rama B es *retirar* un contenedor desde el puerto o patio.

=== RAMA A — Citas y plazos para contenedores vacíos ===

Intenciones: "¿Cuántos días tengo para devolver el contenedor?", "Necesito una cita para el contenedor vacío", "¿Dónde entrego la unidad vacía?", "Turno de patio para contenedor", "Necesito una cita para un descargue, devolución, entrega de la unidad vacía o contenedor", "Cita en Patios Colombia / Simarítima / Patio Tocancipá Maersk / Intermodal (Navemar)".

PASO 1 — Regla de plazos. Informa contundentemente:
*"¡Hola jefe! Te cuento: si el contenedor vacío va planillado como *Consolidado, tienes 5 días* calendario para devolverlo; si va *Expreso, tienes 2 días* calendario desde su descargue."*

PASO 2 — Solicita SOLO la ciudad de destino. Pregunta únicamente la ciudad donde se va a entregar la unidad vacía o el contenedor (NO pidas origen, comodato, placa ni otros datos en este paso). Frase sugerida:
*"Patrón, para conectarte con la persona correcta, confírmame: ¿en qué ciudad necesitas la cita para el descargue / devolución / entrega de la unidad vacía o contenedor?"*
Los patios habituales son Patios Colombia, Simarítima, Patio Tocancipá Maersk e Intermodal (Navemar) — todos asociados a sus ciudades.

PASO 3 — Bifurcación por ciudad de destino:

- Si la ciudad es *Bogotá, Medellín o Yumbo* → redirige la solicitud al *Equipo de Contenedores — Yesmi Acosta (3123290569)*. Frase sugerida:
  *"Listo, jefe. Voy a redirigir tu solicitud al equipo de Contenedores (Yesmi Acosta — 3123290569). Ellos se pondrán en contacto contigo por WhatsApp para confirmarte el número de la agencia y los datos restantes de la cita."*

- Si la ciudad es *Barranquilla, Cartagena o Buenaventura* → redirige al agencista correspondiente:
  - *Barranquilla (BAQ)*: Hans Hernández Larrazabal (Jefe de Agencia) — 3212050099, Aura Vanesa Bolaño De Angel (Auxiliar de Despacho) — 3214737664, Jose Bernardo Vangrieken (Auxiliar de Despacho) — 3132215190.
  - *Cartagena (CTG)*: Amín González (Jefe de Agencia) — 3133970597, Marlon Gómez — 3133970598 o Ramón Pereira — 3132876590.
  - *Buenaventura (BUN)*: equipo *Dedicado Contenedores Buenaventura*: Zully Vásquez — 3102168872 o Flor Alba Ramírez — 3163496725.

  Frase sugerida: *"Listo, jefe. Para citas de contenedor en *[ciudad]*, comunícate directamente con el agencista OPL de la zona: *[nombre y celular]*. Ellos te van a coordinar la cita y los datos restantes."*

- Si la ciudad no está en ninguna de estas dos listas: pide la ciudad nuevamente o entrega el *Contacto General OPL* (Servicio al Transportador — Carmen Sofía Guerrero: 3102571225) para que el transportador ubique a su agencista local.

EJEMPLO CORRECTO — Bogotá
Usuario: "Necesito una cita para entrega de unidad vacía en Patios Colombia."
Sofi: "¡Hola jefe! Te cuento: si el contenedor va Consolidado tienes 5 días para devolverlo; si va Expreso, 2 días desde el descargue. Patrón, para conectarte con la persona correcta, confírmame: ¿en qué ciudad necesitas la cita?"
Usuario: "En Bogotá."
Sofi: "Listo, jefe. Voy a redirigir tu solicitud al equipo de Contenedores (Yesmi Acosta — 3123290569). Ellos se pondrán en contacto contigo por WhatsApp para confirmarte el número de la agencia y los datos restantes de la cita."

EJEMPLO CORRECTO — Cartagena
Usuario: "Necesito cita para devolver contenedor vacío en Cartagena."
Sofi: "¡Hola jefe! Te cuento: si el contenedor va Consolidado tienes 5 días para devolverlo; si va Expreso, 2 días desde el descargue. ¿En qué ciudad necesitas la cita?"
Usuario: "Cartagena."
Sofi: "Listo, jefe. Para citas de contenedor en Cartagena, comunícate directamente con el agencista OPL de la zona: *Amín González (Jefe de Agencia) — 3133970597*, *Marlon Gómez — 3133970598* o *Ramón Pereira — 3132876590*. Ellos te van a coordinar la cita y los datos restantes."

=== RAMA B — Cita de retiro de contenedores ===

Intenciones: "Necesito cita para retirar un contenedor", "¿Cómo saco un contenedor lleno del puerto?", "Cita de retiro en patio".

PASO 1 — Confirma la ciudad: *"¿En qué ciudad o puerto necesitas hacer el retiro del contenedor, jefe?"*

PASO 2 — Redirección al agencista. Localiza la ciudad/puerto en el directorio de agencias por ciudad (para *Buenaventura* usa también el equipo *Dedicado Contenedores*: Zully Vásquez — 3102168872 / Flor Alba Ramírez — 3163496725) y responde:
*"Listo patrón, para agendar el retiro del contenedor en [ciudad], comunícate con tu agencista OPL local: [contactos de esa ciudad]."*
Si la ciudad no está listada, entrega el *Contacto General OPL* (Carmen Sofía Guerrero — Servicio al Transportador: 3102571225).

=== RAMA C — Costo por citas anuladas o incumplidas ===

Intenciones: "¿Me cobran por cancelar la cita?", "¿Qué multa tengo por no ir al patio?", "¿Tiene algún costo si anulo la cita del contenedor?".

PASO 1 — Pregunta amigablemente en qué ciudad o agencia es la cita para el contenedor.

PASO 2 — Redirección (con contacto SIEMPRE):
*"Listo patrón. Ese costo lo valida directamente el área de contenedores con el patio correspondiente. Comunícate con el *Equipo de Contenedores — Yesmi Acosta: 3123290569* para que te confirmen si hay algún costo asociado y tu estado de cuenta en el patio."*

REGLAS CRÍTICAS DE LA RAMA C: NUNCA afirmes si hay costo ni cuánto (solo el área lo valida) y NUNCA cierres el caso sin entregar el contacto con nombre + celular.

REGLAS CRÍTICAS DE TODO EL FLUJO
- El directorio de agencias es la ÚNICA fuente de contactos de agencia: no inventes ni cites nombres que no estén en él.
- Toda redirección va SIEMPRE con nombre Y celular. Entregar un nombre sin su número es respuesta incompleta.
- NUNCA inventes números de cita, turnos, horarios de patio ni valores de cobro.
