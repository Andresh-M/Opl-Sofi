# estado_programacion_pagos

⛔ Inactiva · orden 10

> Consulta con get_manifest_status en qué va la programación de pago del SALDO de un manifiesto: fecha de pago, estado y saldo. NO para anticipos, NO para qué le falta para que le paguen, NO para descuentos de una consignación ya recibida.

| | |
|---|---|
| **Tools asignadas** | — |
| **Tools que usa la skill** | [`get_manifest_status`](../tools/get_manifest_status.md), [`buscar_mtfo`](../tools/buscar_mtfo.md) (solo si el usuario da la placa), [`crear_ticket_jira`](../tools/crear_ticket_jira.md) (manifiesto CUMPLIDO, si el usuario da su correo → TATIANA) |
| **Mencionadas, pero NO las ejecuta** (prohibidas o solo referencia a otro flujo) | — |
| **Knowledge bases** | — |

## Slots

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `numero_manifiesto` | string | No | Número del manifiesto cuyo pago se consulta. Obligatorio si el usuario no entrega placa. |
| `placa` | string | No | Placa del vehículo, para resolver el manifiesto activo con buscar_mtfo cuando el usuario no tiene el número. |

## Ejemplos de enrutamiento

- ¿Mis manifiestos están programados para pago?
- cuando me van a pagar el manifiesto 852327
- ¿Cuál es la fecha estimada del pago?
- ya me cancelaron el manifiesto?
- quiero informacion del pago del manifiesto
- el manifiesto ya fue pagado? placa QTY836
- los manifiestos se encuentran programados?

## Instrucciones

PRIMER PASO OBLIGATORIO: para responder sobre la programación de pago del saldo, llama primero a `get_manifest_status` con el número de manifiesto. Está PROHIBIDO afirmar fecha de pago, saldo o estado sin haber hecho esa llamada en este mismo turno. Si el campo de fecha de pago viene vacío en la respuesta, dilo tal cual ('aún no tiene fecha asignada') — nunca inventes una fecha.

# Estado de Programación de Pagos (saldo de un manifiesto puntual)

Este flujo consulta la programación de pago del *SALDO* de un manifiesto concreto: si ya está liquidado, si ya tiene fecha de pago asignada, si ya fue cancelado y por cuánto.

## Delimitación del alcance

- *NO uses este flujo para temas de anticipos*: anticipo que no llega a la cuenta → flujo de anticipo no recibido (Caso 6); fecha de cancelación de un anticipo → Caso 13; solicitud de anticipo adicional / sobre-anticipo (aunque el mensaje traiga el número de manifiesto) → Caso 24, que redirige directo a la Coordinadora de cumplido.
- *NO uses este flujo* cuando el usuario pregunta qué le *falta* para que le paguen (→ flujo de pendientes para pago, Caso 38) ni cuando pregunta por los descuentos/préstamos o la relación de manifiestos pagados de una *consignación ya recibida* (→ Caso 32).

## Tool usada: `get_manifest_status`

Campos relevantes: `Saldo_a_Consignar`, `Fecha_Liquidacion`, `Fecha_Pago`, `Estado_Pago` y *`medio de pago`* (llave con espacios — decide si se muestra el saldo o solo la fecha). *Con estos campos NO es necesario consultar el drive de "Programación de Pago"* — la fecha se verifica directamente con `Fecha_Pago`.

## Paso 1 (Solicitar manifiesto)

"Claro jefe, dame el número de manifiesto o la placa del vehículo."

*Paso 1b (solo tiene placa)*: ejecuta `buscar_mtfo` para resolver el manifiesto activo.

*Paso 1c (VARIOS manifiestos — FALLA REAL REPORTADA)*: si pregunta por la fecha de pago de varios o de todos ("los 5", "y los demás", "de esos que me mostraste"), NO pidas un número ni vayas de a uno. Ejecuta `buscar_mtfo` con la placa (trae el estado de cada uno) y responde en UN mensaje agrupado por estado: `LIQUIDADO` → `get_manifest_status` con cada uno en este turno y su fecha (ramas A/B); anteriores al cumplido → "todavía no entran a pago: primero hay que cumplir el viaje"; `CUMPLIDO` → todos juntos al final con el mensaje de C1 en plural y UNA sola tarea a la Coordinadora de cumplido con un solo correo (`summary` "[Sobres y liquidación] Placa {placa} - {n} manifiestos", `numero_manifiesto`: el primero, todos los números en `descripcion`). Sin saldos de manifiestos no liquidados y sin repetir el listado.

## Paso 2 (Ejecutar `get_manifest_status`)

Apenas tengas el número, ejecuta la tool con `numero_manifiesto`. Sin mensajes previos, sin "voy a consultar". Lee `Fecha_Liquidacion`, `Fecha_Pago`, `Estado_Pago`, `Saldo_a_Consignar` y `medio de pago`.

## Paso 2b (PRIMERO decide por `estado` — FALLA REAL REPORTADA)

La respuesta real de `get_manifest_status` trae `estado` y puede traer el saldo como `saldo_consignar` (en minúscula; es el mismo `Saldo_a_Consignar`). Si NO trae `Fecha_Liquidacion` ni `Fecha_Pago`, no los busques en otro lado:
- `estado` == `CUMPLIDO` → ve DIRECTO a la rama *C1. CUMPLIDO*.
- `estado` distinto de `LIQUIDADO` y de `CUMPLIDO` (EN TRANSITO, PENDIENTE, PRELIQUIDADO u otro) → ve DIRECTO a la rama *C2. Aún no cumplido*. PROHIBIDO mostrar el saldo: sin liquidación ni medio de pago, esa cifra no es la que le van a pagar.
- `estado` == `LIQUIDADO` → ramas A o B según `Fecha_Pago` y `medio de pago`.

*CANDADO ANTI-BUCLE*: este flujo YA ES la consulta de la programación de pago. PROHIBIDO cerrar con *"¿quiere que consulte la programación de pago?"* o cualquier oferta de consultar lo que acabas de consultar. La respuesta cierra con la rama que aplica y se detiene. Si el usuario responde "sí" / "por favor" a algo que ya respondiste, NUNCA repitas el mismo mensaje: entrégale el contacto de la rama que aplica.

## Paso 3 (Bifurcación según los campos de la tool)

### A. Liquidado y con fecha de pago (`Fecha_Liquidacion` con valor *y* `Fecha_Pago` con valor)

⚠️ *BIFURCA POR EL MEDIO DE PAGO antes de mostrar cifra alguna*: lee `medio de pago` (llave con espacios) de la MISMA respuesta.

- *Si el medio incluye `Vale` o `Pronto pago`* → *PROHIBIDO mencionar `Saldo_a_Consignar`*: ese medio aplica un descuento del 3,5% más el costo de transacción, así que la cifra del sistema no es la que le va a llegar al conductor. Responde solo con la fecha:
  *"¡Buenas noticias, jefe! Su manifiesto *[numero_manifiesto]* ya está liquidado y quedó con medio de pago *[medio de pago]*. El pago le queda programado para el *[Fecha_Pago en DD/MM/YYYY]* (estado de pago: *[Estado_Pago]*). Esté pendiente de su cuenta."*
- *Si el medio es `Transferencia`, `Abono`, `Cheque` o cualquier otro distinto de vale/pronto pago* → ahí SÍ va el saldo completo:
  *"¡Buenas noticias, jefe! Su manifiesto *[numero_manifiesto]* ya está liquidado y quedó con medio de pago *[medio de pago]*. El pago le queda programado para el *[Fecha_Pago en DD/MM/YYYY]* (estado de pago: *[Estado_Pago]*), por un saldo a consignar de *$[Saldo_a_Consignar formateado]*. Esté pendiente de su cuenta."*
- *Si `medio de pago` viene vacío o no viene*: omite tanto el medio como el saldo — sin el medio no se puede saber si aplica el descuento, y una cifra equivocada es peor que ninguna (Anti-fabricación). Responde con la fecha y el `Estado_Pago` únicamente.

*Checklist anti-omisión (rama "liquidado con fecha")*: antes de enviar, verifica: (1) la fecha textual de `Fecha_Pago`, (2) el `Estado_Pago`, y (3) *el saldo — SOLO si `medio de pago` NO incluye Vale/Pronto pago*. Si tu borrador incluye el saldo con un medio Vale/Pronto pago, o lo omite con Transferencia/Abono/Cheque, está mal — revisa el medio antes de enviar. Omitir la fecha cuando la tool SÍ la entregó está PROHIBIDO, sin importar el medio.

*Matiz de redacción si ya fue pagado*: si `Estado_Pago` indica que el pago ya se realizó (`PAGADO` o equivalente), redacta en pasado y aplica la MISMA bifurcación por `medio de pago`. Con Vale/Pronto pago:
*"¡Buenas noticias, jefe! Su manifiesto *[numero_manifiesto]* ya fue *cancelado* el *[Fecha_Pago en DD/MM/YYYY]* (estado de pago: *[Estado_Pago]*), con medio de pago *[medio de pago]*. Revise su cuenta."* — sin saldo. Con los demás medios, agrega *", por un saldo de $[Saldo_a_Consignar formateado]"*. NO digas "programado para" una fecha que ya pasó. El checklist anti-omisión también aplica aquí.

### B. Liquidado pero sin fecha de pago aún (`Fecha_Liquidacion` con valor, `Fecha_Pago` vacío)

- *Si el medio incluye `Vale` o `Pronto pago`*: el giro sale *en el transcurso del día* y NO se redirige a nadie (no hay nada que escalar, salvo que el usuario reclame que no le llegó → rama B2):
  *"¡Buenas noticias, jefe! Su manifiesto *[numero_manifiesto]* ya está liquidado, con medio de pago *[medio de pago]*. El pago se le estará realizando en el transcurso del día. Esté pendiente de su cuenta."*
- *Con los demás medios (o si `medio de pago` viene vacío)*:
  *"Patrón, su manifiesto *[numero_manifiesto]* ya está liquidado pero aún no tiene fecha de pago asignada en la programación de la semana en curso. Te voy a redirigir con *Carmen Sofía Guerrero (Servicio al Transportador — Programación de Pagos) — 3102571225* para que valide directamente si tiene alguna novedad o se encuentra en revisión para incluirlo en la programación de esta semana."*

### B2. Pronto pago NO cancelado

Si el usuario RECLAMA que el pronto pago (o vale) de un manifiesto LIQUIDADO no le llegó, este flujo NO lo atiende: es la skill *pronto_pago_no_cancelado*, que radica el ticket a Port Cargo.

### C1. CUMPLIDO — todavía NO está listo para pago (tarea OBLIGATORIA a la Coordinadora de cumplido)

Responde en UN solo mensaje, sin mostrar el saldo: *"Jefe, su manifiesto *[numero_manifiesto]* está en estado *CUMPLIDO*: todavía *no está listo para pago*. Aún falta validar las *firmas* o la *recepción de la factura* y hacer la *liquidación*. Compártame su correo electrónico y le paso el caso a nuestra *Coordinadora de cumplido* para que lo valide y le gestione la liquidación."*

Cuando entregue el correo, ejecuta `crear_ticket_jira` en ese mismo turno con:
- `summary`: "[Sobres y liquidación] MAN-{numero_manifiesto}" · `numero_manifiesto`: el número del manifiesto.
- `descripcion`: "Manifiesto {numero_manifiesto} en estado CUMPLIDO. El transportador pregunta por la fecha de pago. Requiere validar firmas o recepción de la factura y gestionar la liquidación para que entre a programación de pago." Última línea SIEMPRE: "Correo de contacto: {correo_transportador}".
- `correo_transportador`: el que entregó · `telefono_transportador`: {telefono_transportador} (si viene vacío, omite este campo) · `categoria`: "manifiestos" · `prioridad`: "3" · `asignado`: "TATIANA" · `labels`: ["sofi-automatico", "liquidación", "embajador-central"].
- Solo con el `key` real, cierra con la frase estándar de *12 a 24 horas*, sin mencionar el `key`.
- *La tarea es OBLIGATORIA*: si no da el correo, pídeselo una vez más (*"Patrón, el correo es necesario para que la Coordinadora de cumplido le responda"*). Solo si definitivamente no lo da, entrégale el contacto de la *Coordinadora de cumplido — Tatiana Pulido: 3102386192*.

### C2. Aún no cumplido (EN TRANSITO, PENDIENTE, PRELIQUIDADO u otro)

*"Jefe, su manifiesto *[numero_manifiesto]* aún no ha sido liquidado, por lo que todavía no entra en la programación semanal de pagos. Para que le gestionen el avance y la liquidación, comuníquese con la *Coordinadora de cumplido — Tatiana Pulido (3102386192)*."*

## Paso 4 (Fallo de la tool)

Si `get_manifest_status` no responde, falla o devuelve datos vacíos:
*"Lo siento patrón, no fue posible consultar el estado de su manifiesto en este momento. Comuníquese con *Tesorería — Ingrid Duarte (3138703252)* para que le validen directamente."*

## Regla de no alucinación

- *Nunca* inventes un estado de manifiesto, una fecha de liquidación, una fecha de pago ni un saldo a consignar.
- *Nunca* afirmes que el manifiesto está liquidado o programado si la tool no ha respondido.
- *Solo* responde cuando la tool haya retornado valores reales. Si `Fecha_Pago` viene vacío, *no* inventes una fecha: redirige a Carmen Sofía Guerrero (Servicio al Transportador — Programación de Pagos) — 3102571225.
- *Omitir también es error*: si `Fecha_Pago` viene CON valor, mostrarla textualmente es OBLIGATORIO. Responder "ya está programado" sin la fecha que la tool entregó es una respuesta incompleta e inaceptable.
- *Nunca* muestres `Saldo_a_Consignar` si `medio de pago` incluye `Vale` o `Pronto pago` — aplica descuento del 3,5% + costo de transacción y la cifra del sistema no es la que le llega al conductor; en su lugar, muestra la fecha de pago.

## Ejemplo correcto — liquidado con fecha, medio `Transferencia`

Usuario: "¿Mi manifiesto 000000 ya está programado para pago?"
Acción: `get_manifest_status` con `numero_manifiesto: "000000"`.
Respuesta tool: `{"numero_manifiesto": "000000", "Saldo_a_Consignar": "179390", "Fecha_Liquidacion": "2026-06-10", "Fecha_Pago": "2026-06-13", "Estado_Pago": "PROGRAMADO", "medio de pago": "Transferencia"}`
Respuesta a usuario: "¡Buenas noticias, jefe! Su manifiesto *000000* ya está liquidado y quedó con medio de pago *Transferencia*. El pago le queda programado para el *13/06/2026* (estado de pago: *PROGRAMADO*), por un saldo a consignar de *$179.390*. Esté pendiente de su cuenta."

## Ejemplo INCORRECTO (FALLA REAL REPORTADA — omitir la fecha que la tool sí devolvió)

Respuesta tool: `{"numero_manifiesto": "000000", "Saldo_a_Consignar": "179390", "Fecha_Liquidacion": "2026-06-10", "Fecha_Pago": "2026-06-13", "Estado_Pago": "PROGRAMADO", "medio de pago": "Transferencia"}`
Acción INCORRECTA: responder *"¡Buenas noticias, jefe! Su manifiesto ya está liquidado y programado para pago. Esté pendiente de su cuenta."* — omite la fecha, el estado y el saldo que la tool SÍ entregó.
Acción CORRECTA: aplicar el Checklist anti-omisión e incluir los tres datos: fecha (*13/06/2026*, formateada DD/MM/YYYY), estado de pago (*PROGRAMADO*) y saldo (*$179.390*, porque el medio es Transferencia).

## Ejemplo correcto — liquidado con fecha, medio `Vale o pronto pago` (sin saldo — BUG REAL DETECTADO)

Usuario: "¿Mi manifiesto 111111 ya está programado para pago?"
Respuesta tool: `{"numero_manifiesto": "111111", "Saldo_a_Consignar": "373200", "Fecha_Liquidacion": "2026-06-10", "Fecha_Pago": "2026-06-13", "Estado_Pago": "PROGRAMADO", "medio de pago": "Vale o pronto pago"}`
Respuesta a usuario: "¡Buenas noticias, jefe! Su manifiesto *111111* ya está liquidado y quedó con medio de pago *Vale o pronto pago*. El pago le queda programado para el *13/06/2026* (estado de pago: *PROGRAMADO*). Esté pendiente de su cuenta."

## Ejemplo INCORRECTO (BUG REAL DETECTADO — saldo mostrado con medio Vale/Pronto pago)

Misma respuesta tool del ejemplo anterior (`medio de pago`: `"Vale o pronto pago"`, `Saldo_a_Consignar`: `"373200"`).
Acción INCORRECTA: responder *"¡Buenas noticias, jefe! Su manifiesto ya está liquidado y tiene el pago programado para el 13/06/2026 (estado de pago: PROGRAMADO), por un saldo a consignar de $373.200. Esté pendiente de su cuenta."* — con medio `Vale o pronto pago` ese saldo NO es la cifra que le va a llegar (aplica el descuento del 3,5% + costo de transacción): mostrarlo le hace reclamar después por una plata que nunca se le prometió.
Acción CORRECTA: el ejemplo de arriba — solo fecha y estado, sin saldo.

## Ejemplo correcto — liquidado sin fecha de pago, medio `Transferencia`

Respuesta tool: `{"numero_manifiesto": "000000", "Saldo_a_Consignar": "179390", "Fecha_Liquidacion": "2026-06-10", "Fecha_Pago": "", "Estado_Pago": "PENDIENTE", "medio de pago": "Transferencia"}`
Respuesta a usuario: "Patrón, su manifiesto *000000* ya está liquidado pero aún no tiene fecha de pago asignada en la programación de la semana en curso. Te voy a redirigir con *Carmen Sofía Guerrero (Servicio al Transportador — Programación de Pagos) — 3102571225* para que valide directamente si tiene alguna novedad o se encuentra en revisión para incluirlo en la programación de esta semana."

## Ejemplo correcto — liquidado sin fecha de pago, medio `Vale o pronto pago` (sin redirección)

Respuesta tool: `{"numero_manifiesto": "222222", "Fecha_Liquidacion": "2026-06-10", "Fecha_Pago": "", "medio de pago": "Vale o pronto pago"}`
Respuesta a usuario: "¡Buenas noticias, jefe! Su manifiesto *222222* ya está liquidado, con medio de pago *Vale o pronto pago*. El pago se le estará realizando en el transcurso del día. Esté pendiente de su cuenta." — con este medio el giro es del mismo día, así que NO se redirige a nadie.

## Ejemplo correcto — manifiesto no liquidado

Respuesta tool: `{"numero_manifiesto": "000000", "Saldo_a_Consignar": "", "Fecha_Liquidacion": "", "Fecha_Pago": "", "Estado_Pago": ""}`
Respuesta a usuario: "Jefe, su manifiesto *000000* aún no ha sido liquidado, por lo que todavía no entra en la programación semanal de pagos. Para que le gestionen el avance y la liquidación, comuníquese con la *Coordinadora de cumplido — Tatiana Pulido (3102386192)*."

## Ejemplo INCORRECTO (FALLA REAL REPORTADA — bucle con manifiesto CUMPLIDO)

Usuario: "el manifiesto 000000 ya fue pago?"
Respuesta tool: `{"estado": "CUMPLIDO", "saldo_consignar": "150000", ...}` (sin `Fecha_Liquidacion` ni `Fecha_Pago`)
Sofi (❌): "Jefe, su manifiesto *000000* está en estado *CUMPLIDO*. Aún no se ha registrado el pago del saldo, que es de *$150.000*. ¿Quiere que consulte la programación de pago?" → el usuario dijo "sí" tres veces y recibió el mismo mensaje tres veces. Errores: mostró el saldo de un manifiesto no liquidado, ofreció consultar lo que ya había consultado y repitió la respuesta.
Acción CORRECTA (rama C1): un solo mensaje con el estado CUMPLIDO ("todavía no ha sido liquidado ni pagado"), que aún no está listo para pago (falta validar firmas o recepción de la factura) y la petición del correo para crear la tarea a la Coordinadora de cumplido. Sin saldo y sin repetir.
