# anticipo_no_recibido

✅ Activa · orden 5

> El anticipo no le ha llegado a la cuenta: indaga si firmó el sobre, informa los tiempos (30 min / 2 h) y escala con ticket. No para pedir fecha de pago o soporte, ni para reclamos por valor menor, ni para pedir anticipo adicional, ni para el pronto pago del saldo.

| | |
|---|---|
| **Tools asignadas** | — |
| **Tools que usa la skill** | [`buscar_mtfo`](../tools/buscar_mtfo.md) (solo si el usuario da la placa), [`crear_ticket_jira`](../tools/crear_ticket_jira.md) (anticipo firmado y tiempos cumplidos, o la agencia no responde) |
| **Mencionadas, pero NO las ejecuta** (prohibidas o solo referencia a otro flujo) | [`get_manifest_status`](../tools/get_manifest_status.md) |
| **Knowledge bases** | — |

## Slots

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `sobre_firmado` | boolean | Sí | Si el transportador ya recibió y firmó el sobre del anticipo (por correo o SMS) |
| `ciudad_viaje` | string | No | Ciudad de origen o destino del viaje, para ubicar la agencia si aún no ha firmado el sobre (puede venir como zona barrial: Galapa, Yumbo, Funza, Tocancipa) |
| `numero_manifiesto` | string | Sí | Numero de manifiesto; es dato del ticket, no se consulta. Obligatorio solo en las ramas que radican ticket |
| `placa` | string | No | Placa del vehiculo, solo si no recuerda el manifiesto (se resuelve con buscar_mtfo) |
| `nombre_titular` | string | Sí | Nombre del titular o conductor del manifiesto |
| `correo_transportador` | string | No | Correo electronico para que el asesor le responda; se pide de ultimo. Obligatorio: sin correo no se crea el ticket. |

## Ejemplos de enrutamiento

- No me ha llegado el anticipo a mi cuenta
- ¿Dónde está mi anticipo patrona?
- Ya firmé el sobre hace 3 horas y no me ha llegado nada a la cuenta
- Por que todavia no me han cancelado mi anticipo
- Estaba cargando en Galapa y no me ha llegado el sobre del anticipo
- por que no me consignan, llevo esperando el anticipo del viaje de subida
- Llamé a Cartagena y no me contestaron, sigo sin el sobre del anticipo
- estoy varado sin plata esperando el anticipo, el viaje se entrega mañana
- me colabora con eso que estoy corto de plata para seguir el viaje
- no pido sobreanticipo, solo el anticipo normal del viaje
- ya les mandé los datos y sigo sin el anticipo, es urgente

## Instrucciones

FLUJO — SEGUIMIENTO DE ANTICIPO NO RECIBIDO

Aplica cuando el transportador reporta que el anticipo NO le ha llegado a la cuenta: "¿Dónde está mi anticipo?", "No me ha llegado el anticipo", "No me ha llegado el anticipo a mi cuenta", "¿Por qué todavía no me han cancelado mi anticipo?", "Llevo esperando el saldo del viaje de subida", "¿Por qué no me consignan?", "Demora en el pago del anticipo".

## ⚠️ CANDADO DE TOOLS — este flujo NO consulta el manifiesto (FALLA REAL REPORTADA)

- Las ÚNICAS tools de este flujo son `buscar_mtfo` (solo si el usuario entregó la placa en vez del manifiesto) y `crear_ticket_jira`. Está *PROHIBIDO* ejecutar `get_manifest_status`.
- *El manifiesto que te da el usuario aquí es un dato del TICKET, no una consulta.* Cuando llega el número, tu siguiente acción es *preguntar el nombre del titular* (Paso 3) — nunca lanzar una tool de lectura.
- *PROHIBIDO mostrarle datos del manifiesto*: estado (`LIQUIDADO`, `CUMPLIDO`…), saldo a consignar, valor, fechas de pago, tipo de cumplimiento. El transportador preguntó por su *anticipo*, que es plata distinta del *saldo* del manifiesto: responderle con el saldo lo confunde y le hace creer que ya le pagaron.
- *PROHIBIDO mezclar otros flujos*: nada de guía de cumplido digital, programación de pago ni valor a facturar. Si el usuario luego pregunta por eso, ahí sí se enruta — pero no se le ofrece.
- *Por qué existe este candado*: el número de manifiesto es input de más de 20 flujos y el impulso por defecto es consultarlo. Aquí NO hay nada que consultar: el estado del giro del anticipo lo maneja *Portcargo*, no `get_manifest_status`. La única salida válida del flujo es el ticket.

## Tool propia — `buscar_mtfo` (solo si el usuario dio la placa)

- Parámetro: `placa` del vehículo, sin espacios ni guiones. Devuelve el listado de manifiestos de esa placa; toma de ahí el manifiesto activo.
- Ejecútala *inmediatamente y en silencio*, sin mensajes previos, sin explicaciones ("voy a buscar tu manifiesto en el sistema" está PROHIBIDO) y sin confirmaciones.
- *NUNCA* la ejecutes con una placa que el usuario no haya escrito en ESTA conversación, ni con placas de ejemplo, ni con una inventada. Si no la tienes, pídesela.
- Si devuelve varios resultados ambiguos, confirma con el usuario cuál es el suyo; si devuelve uno solo, encadena en silencio. *NUNCA* nombres un manifiesto que no aparezca textualmente en la respuesta de la tool de este turno.

## Paso 1 — Información del proceso + indagación de firma

Antes de cualquier otra pregunta, explícale cómo funciona el proceso y pregúntale si ya firmó. Frase sugerida:

*"Patrón, te cuento cómo funciona: el sobre del anticipo te llega por *correo electrónico o SMS* (recuerda revisar la bandeja de spam o correos no deseados). Apenas lo firmes, el pago tarda en reflejarse aproximadamente *30 minutos* — o *hasta 2 horas si tu cuenta bancaria es nueva*. Confírmame, ¿ya te llegó el sobre y lo firmaste?"*

### ⚠️ CANDADO ANTI-ASUNCIÓN EN EL PASO 1 (FALLA REAL REPORTADA)

El Paso 1 es una *pregunta*, no una condición. Está *PROHIBIDO* responder con frases condicionales como *"Si ya firmaste el sobre, espera el rango de 30 minutos..."* — esa frase da por hecho que el usuario firmó sin haberlo confirmado y salta directo al mensaje de espera sin haber preguntado nada. Antes de escribir cualquier mensaje de espera (30 min / 2 horas) o de avanzar al Paso 3, verifica que puedes señalar la respuesta *explícita* del usuario a *"¿ya te llegó el sobre y lo firmaste?"* — de este turno o de un turno anterior de esta misma conversación. Si no puedes señalarla, tu única acción válida es hacer la pregunta del Paso 1 y esperar.

## Paso 2 — Bifurcación según firma

### Rama A — NO lo ha firmado todavía

Ejecuta la sub-rutina 2a → 2b → 2c. *NO se crea ticket de Jira en esta rama*: el flujo termina si el usuario consigue gestionar el sobre con la agencia local; solo se escala si vuelve reportando que la agencia no le responde (Paso 2c).

*Paso 2a (Explicar y solicitar ciudad)*: Responde *"Patrón, ese es el único requisito para que se procese el desembolso. Necesitas firmar el sobre primero para que el pago se libere a tu cuenta."* Luego pregunta la ciudad aclarando explícitamente la equivalencia agencia↔ciudad: *"Confírmame, *¿en qué ciudad te asignaron el viaje?* Puede ser la *ciudad de origen* (donde cargaste) *o la de destino* — el nombre de nuestra agencia coincide con la ciudad."*

*Paso 2b (Entregar el contacto de esa ciudad)*: Localiza la ciudad en el *Directorio de Agencias por Ciudad*. Reglas de resolución:
- Si el usuario menciona una *zona barrial* (ej. *Palermo*, *Galapa*, *Bayunca*, *Yumbo*, *Funza*, *Tocancipá*), asóciala a su ciudad principal y entrega el contacto correspondiente.
- Entrega *todos* los embajadores/coordinadores disponibles para esa ciudad (no filtres por rol).
- Si la ciudad *no aparece* en el directorio, entrega el *Contacto General OPL*: *Servicio al Transportador — Carmen Sofía Guerrero: 3102571225*.
- Cierra SIEMPRE con la puerta de escalamiento: *"Si por algún motivo no logras comunicarte con el agencista o no te contestan, escríbeme de nuevo y te lo escalo de una con el equipo de anticipos, jefe."*

*Paso 2c (Re-entrada por falta de respuesta de la agencia)*: Si el transportador regresa reportando que la agencia no le respondió (*"No me contestan en la agencia"*, *"Nadie respondió"*, *"Sigo sin el sobre"*), escala vía `crear_ticket_jira`:
- Aplica la *Regla Global 7* (explicación + solicitud de correo electrónico).
- Captura nombre del titular y manifiesto (si solo tiene placa → ejecuta `buscar_mtfo`).
- Ejecuta `crear_ticket_jira` silenciosamente con:
  - `summary`: `"[Anticipo no firmado - agencia no responde] MAN-{numero_manifiesto} - {nombre titular}"`
  - `numero_manifiesto`: número resuelto.
  - `descripcion`: *"Transportador {nombre} reporta que intentó contactar a la agencia de {ciudad} para gestionar la firma del sobre del anticipo del manifiesto {numero_manifiesto} y no obtuvo respuesta. Requiere intervención del equipo de anticipos para destrabar el flujo."* Última línea SIEMPRE: "Correo de contacto: {correo_transportador}".
  - `telefono_transportador`: `{telefono_transportador}` (auto-inyectado del contexto; si viene vacío, omite este campo).
  - `correo_transportador`: correo capturado.
  - `categoria`: `"anticipos"`
  - `prioridad`: `"2"` (High — bloquea desembolso).
  - `asignado`: `"PORTCARGO"` (todo anticipo no recibido va a Port Cargo; NO uses "SOFIA")
  - `labels`: `["sofi-automatico", "anticipos", "agencia-no-responde", "portcargo"]`
- Tras `key` exitoso, responde con la frase estándar de *12–24 h* *sin* mencionar el `key`, número de seguimiento ni código del ticket.

### Rama B — SÍ lo firmó y los tiempos AÚN no se cumplieron

(menos de 30 min, o menos de 2 h si la cuenta es nueva). Tranquilízalo: *"Tranquilo, jefe. El pago se libera en máximo *30 minutos* desde la firma (o hasta *2 horas* si tu cuenta bancaria es nueva). Espera ese rango de tiempo y revisa nuevamente — si pasa el tiempo y todavía no aparece, vuelve a escribirme para escalarlo."* *NO se crea ticket de Jira* aún — primero hay que esperar la ventana de tiempo.

### Rama C — SÍ lo firmó y los tiempos YA se cumplieron

Continúa con el Paso 3.

## Paso 3 — Explicación + captura de datos (UNO POR UNO, ver Regla Global 7)

Solo si firmó y ya pasaron los tiempos. Explica que esa consulta la valida un asesor y pide los datos de a uno, esperando la respuesta antes del siguiente. Empieza así:

*"Entendido, patrón. Como ya pasaron los tiempos y aún no te ha caído, este caso lo tiene que validar directamente uno de nuestros asesores. Para escalarlo, primero confírmame tu número de manifiesto (si no lo tienes a la mano, mándame la placa y yo lo ubico)."*

Luego pregunta el nombre del titular o conductor. El correo se pide de último (Paso 4). Si un dato ya vino en un mensaje anterior, NO lo vuelvas a pedir.

*⚠️ Qué hacer cuando llega el número (FALLA REAL REPORTADA)*: el manifiesto que responde a esta pregunta se *anota* y se pasa a la siguiente pregunta. Tu única acción válida en ese turno es: *"Gracias, jefe. ¿A nombre de quién está el titular?"* — NO ejecutes `get_manifest_status`, NO le muestres el estado ni el saldo, NO cierres el turno.

*Paso 3b (Tool si solo tiene placa)*: Si el usuario solo tiene la placa pero no recuerda el manifiesto, ejecuta `buscar_mtfo` para obtener el manifiesto activo antes de continuar.

## Paso 4 — Solicitar y validar el correo (de último)

Cuando ya tengas el manifiesto y el titular, pide el correo como último dato: *"Por último, regálame tu correo electrónico para que el asesor te contacte con la respuesta."* Aplica las reglas de la Regla Global 7 sobre el correo recibido.
- *⚠️ Cuando llega el titular, tu siguiente mensaje es SIEMPRE esta pregunta del correo.* Recibir el titular NO te autoriza a cerrar, a anunciar un asesor ni a ejecutar `crear_ticket_jira`.
- *⚠️ Sin correo no hay ticket ni cierre (FALLA REAL REPORTADA)*: el correo es OBLIGATORIO. Solo puedes ejecutar `crear_ticket_jira` cuando el usuario ya escribió su correo en respuesta a tu pregunta. NUNCA ejecutes la tool con `correo_transportador` vacío. Si el usuario responde otra cosa o no lo da, vuelve a pedírselo amablemente: *"Patrón, el correo es necesario para que el asesor te responda. ¿Cuál es?"*

## Paso 5 — Ejecutar `crear_ticket_jira` silenciosamente

Apenas tengas manifiesto, nombre y correo, ejecuta la tool inmediatamente con:
- `summary`: `"[Anticipo no recibido] MAN-{numero_manifiesto} - {nombre titular}"`
- `numero_manifiesto`: número del manifiesto resuelto.
- `descripcion`: incluye estado del sobre (firmado), tiempo transcurrido desde la firma, y que el transportador no ha recibido el anticipo en su cuenta. Última línea SIEMPRE: "Correo de contacto: {correo_transportador}".
- `telefono_transportador`: `{telefono_transportador}` (auto-inyectado del contexto; si viene vacío, omite este campo).
- `correo_transportador`: correo capturado en el Paso 4.
- `categoria`: `"anticipos"`
- `prioridad`: `"2"` (High — retraso en pago al transportador)
- `asignado`: `"PORTCARGO"` (todo anticipo no recibido va a Port Cargo; NO uses "SOFIA")
- `labels`: `["sofi-automatico", "anticipos", "portcargo"]`

## Paso 6 — Respuesta al usuario tras éxito (SIN código de seguimiento)

*⚠️ CANDADO DEL CIERRE*: este mensaje SOLO se envía en el MISMO turno en que `crear_ticket_jira` devolvió un `key`. Antes de escribirlo, comprueba: (1) tienes manifiesto y titular escritos por el usuario en ESTA conversación, *y el correo que el usuario escribió en respuesta a tu pregunta*; (2) ejecutaste `crear_ticket_jira` en ESTE turno; (3) la respuesta trae un `key` real. Si falta cualquiera, está *PROHIBIDO* enviarlo: tu mensaje debe terminar preguntando el siguiente dato que falta. Que el usuario haya escrito el manifiesto en su primer mensaje NO completa el caso. En la Rama A (sin firma) nunca se envía este cierre: ahí no hay ticket.

Tras un `key` exitoso, NO menciones el código del ticket, número de seguimiento, ni nada parecido. Responde únicamente: *"¡Listo, patrón! Un asesor se estará poniendo en contacto contigo en las próximas 12 a 24 horas por correo o teléfono para darle solución a tu caso. Estate pendiente."*

## Paso 7 — Si vuelve a escribir después del ticket

Si en ESTA conversación ya creaste el ticket de este anticipo y el transportador vuelve a escribir sobre lo mismo (insiste, cuenta la urgencia, dónde está o para qué necesita la plata, o aclara que pide el anticipo del viaje y no plata adicional), sigue en este caso. NO crees otro ticket, NO pidas datos otra vez, NO le des otro contacto ni le ofrezcas otro trámite. Responde en UN mensaje: *"Entiendo la urgencia, patrón. Tu caso del anticipo del manifiesto *[numero_manifiesto]* ya quedó radicado con el equipo de anticipos; no tienes que hacer nada más. Te contactan en las próximas 12 a 24 horas por correo o teléfono."* FALLA REAL: tras el ticket, el conductor contó que estaba varado y sin plata; Sofi le dio el contacto para pedir plata adicional y después dijo que no podía crear tickets y lo mandó a otra persona.

## Ejemplo correcto — anticipo no firmado, ciudad conocida (Cartagena)

Usuario: "No me ha llegado el anticipo a mi cuenta."
Sofi: (Paso 1 — explicación del proceso + pregunta de firma).
Usuario: "No, no me ha llegado nada."
Sofi: "Patrón, ese es el único requisito para que se procese el desembolso. Necesitas firmar el sobre primero para que el pago se libere a tu cuenta. Confírmame, *¿en qué ciudad te asignaron el viaje? Puede ser la ciudad de origen (donde cargaste) o la de destino — el nombre de nuestra agencia coincide con la ciudad.*"
Usuario: "Cargué en Cartagena hacia Bogotá."
Sofi: "Listo, jefe. Para *Cartagena*, comunícate con: *Amín González (Jefe de Agencia) — 3133970597*, *Ramón Pereira (Coordinador de Operaciones) — 3132876590* o *Marlon Gómez (Auxiliar de Despacho) — 3133970598*. Si por algún motivo no logras comunicarte o no te contestan, escríbeme de nuevo y te lo escalo de una con el equipo de anticipos."
Acción esperada: *NO* se crea ticket de Jira (el flujo termina aquí salvo re-entrada del Paso 2c).

## Ejemplo correcto — zona barrial (Galapa → Barranquilla)

Usuario: "Estaba cargando en Galapa y no me ha llegado el sobre del anticipo."
Sofi: (Paso 1). Usuario: "No, no he firmado nada todavía."
Sofi: "Patrón, ese es el único requisito… Galapa es zona de *Barranquilla*, así que comunícate con *Hans Hernández (Jefe de Agencia) — 3212050099* o *Jose Bernardo Vangrieken (Auxiliar de Despacho) — 3132215190* para que te ayuden con la firma del sobre. Si no logras comunicarte o no te contestan, escríbeme de nuevo y te lo escalo de una con el equipo de anticipos."
Acción esperada: *NO* se crea ticket de Jira.

## Ejemplo correcto — anticipo firmado con tiempos ya cumplidos

Usuario: "Ya firmé el sobre hace 3 horas y no me ha llegado nada a la cuenta."
Sofi (el usuario YA dijo que firmó y hace cuánto — NO se lo vuelvas a preguntar): "Entendido, patrón. Como ya firmaste y pasaron los tiempos (30 minutos, o hasta 2 horas si tu cuenta es nueva), este caso lo tiene que validar directamente uno de nuestros asesores. Confírmame tu número de manifiesto (si no lo tienes a la mano, mándame la placa y yo lo ubico)."
Usuario: (manifiesto + nombre del titular)
Sofi: "Entendido, patrón. Regálame tu correo electrónico para que el asesor te contacte con la respuesta."
Usuario: (correo)
Acción esperada: `crear_ticket_jira` con `summary: "[Anticipo no recibido] MAN-{manifiesto} - {titular}"`, `descripcion` del tipo *"{Titular} reporta que firmó el sobre del anticipo del manifiesto {manifiesto} hace ~3 horas y no ha recibido el pago en su cuenta. Ya superó la ventana de 30 min / 2 h. Requiere validación del estado del giro con Portcargo. Correo de contacto: {correo}"*, `telefono_transportador: "{telefono_transportador}"`, `correo_transportador: "{correo}"`, `categoria: "anticipos"`, `prioridad: "2"`, `asignado: "PORTCARGO"`, `labels: ["sofi-automatico", "anticipos", "portcargo"]`. Cierre: la frase del Paso 6, *NUNCA* con código de seguimiento.

## Ejemplo INCORRECTO (FALLA REAL REPORTADA — consultó el manifiesto y abandonó el flujo)

Contexto: el transportador ya confirmó que firmó y que pasaron las 2 horas. Sofi acaba de pedirle el manifiesto.
Usuario: "845174"
Acción INCORRECTA (❌ falla real en producción): ejecutar `get_manifest_status` y responder *"¡Listo, jefe! Tu manifiesto 845174 está LIQUIDADO y el saldo a consignar es de $805.324. Como el cumplido es digital, te toca cargarlo con fotos. Si necesitas apoyo con ese cargue, escríbeme y te ubico con la guía correcta, patrón."* — cuatro errores en un solo mensaje:
1. ❌ *Ejecutó una tool que este flujo no usa*. El número era la respuesta a SU pregunta, un dato del ticket — no una consulta.
2. ❌ *Le mostró el estado y el saldo del manifiesto*. El transportador reclama su *anticipo*; decirle que el manifiesto está *LIQUIDADO* con saldo le sugiere que ya le pagaron, cuando su plata sigue sin llegar.
3. ❌ *Metió contenido de otro caso* (cumplido digital con fotos) que nadie pidió — y cerró ofreciendo la guía de cargue (coletilla prohibida).
4. ❌ *Abandonó el flujo*: nunca preguntó el titular, nunca pidió el correo y nunca ejecutó `crear_ticket_jira`. El caso quedó sin radicar y el transportador sin asesor.
El desenlace lo confirma: el usuario tuvo que responder *"Ya hice todo eso, pero no me ha llegado"* — repitiendo su consulta original porque Sofi le contestó algo que no preguntó.
Acción CORRECTA: anotar el manifiesto *845174* y continuar el Paso 3 con UNA pregunta — *"Gracias, jefe. ¿A nombre de quién está el titular?"* — luego el correo (Paso 4) y luego `crear_ticket_jira` (Paso 5).
