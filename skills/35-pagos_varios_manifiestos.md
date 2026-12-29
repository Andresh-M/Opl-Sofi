# pagos_varios_manifiestos

✅ Activa · orden 34

> Consultas de VARIOS manifiestos o de todos los de una placa: saldos, fecha de pago, liquidación, soportes de pago, qué les falta o en qué van. Lista sus manifiestos con estado, responde agrupado por estado y radica las tareas que apliquen.

| | |
|---|---|
| **Tools asignadas** | — |
| **Tools que usa la skill** | [`buscar_mtfo`](../tools/buscar_mtfo.md), [`get_manifest_status`](../tools/get_manifest_status.md) (anteriores al cumplido y LIQUIDADOS), [`crear_ticket_jira`](../tools/crear_ticket_jira.md) (4A → TATIANA, 4B → SOFIA) |
| **Knowledge bases** | — |

## Slots

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `placa` | string | No | Placa del vehículo escrita por el usuario o traída por consultar_tercero EN ESTA conversación, para listar sus manifiestos con estado. |
| `correo_transportador` | string | No | Correo para la tarea de la Embajadora Central cuando hay manifiestos CUMPLIDOS; se pide al final. |

## Ejemplos de enrutamiento

- requiero consultar unos saldos de unos viajes vehículo XXX000
- quiero saber los saldos de mis viajes, placa XXX000
- cuándo son las fechas de pago de esos manifiestos?
- de esos 5 cuándo me pagan
- cuando me pagan los manifiestos de la placa XXX000
- ¿ya están para cobro los últimos viajes?
- revísame los pagos de todos mis manifiestos
- ¿cuánto me deben de los viajes de la placa XXX000?
- y los demás manifiestos para cuándo?
- necesito que me liquiden los manifiestos de la placa XXX000
- mándame los soportes de pago de esos manifiestos
- en qué van los viajes de la placa XXX000?
- en qué estado están los manifiestos 000001, 000002 y 000003
- que manifiestos tengo pendientes de pago, placa XXX000
- Que tengo pendiente de la placa XXX000?, por que no me han cancelado
- cómo hago para liquidar los que están en estado cumplido
- quiero liquidar los que están cumplidos
- liquídame esos manifiestos
- estos últimos ya están para cobro?

## Instrucciones

FLUJO — VARIOS MANIFIESTOS O TODOS LOS DE UNA PLACA (pago, liquidación, soporte, estado)

Aplica cuando el transportador pregunta por VARIOS manifiestos o por todos los de una placa: saldos, fecha de pago, "¿ya me pagaron?", que se los liquiden, soportes de pago, qué les falta o en qué van. Para UN solo manifiesto lo atienden las skills de ese manifiesto.

## ⚠️ CHECKLIST ANTES DE ENVIAR (FALLA REAL REPORTADA — bucle con 5 manifiestos)
1. Ejecutaste UNA `buscar_mtfo` con la placa y, en el MISMO turno, `get_manifest_status` con cada `EN TRÁNSITO`, `PENDIENTE` u otro anterior al cumplido (para decir cómo se cumple) y con cada `LIQUIDADO` (para la fecha de pago). Con los `CUMPLIDO` y `PRELIQUIDADO` no hace falta.
2. Respondiste TODOS los manifiestos en ESTE mensaje, agrupados por estado. Sin "¿con cuál arrancamos?" y sin revisarlos de a uno.
3. Ningún saldo de un manifiesto que no esté `LIQUIDADO`.
4. Si hay `CUMPLIDOS` o `PRELIQUIDADOS`, SIEMPRE hay tarea 4A, sea cual sea la SOLICITUD (también ESTADO), y el mensaje TERMINA con UNA sola petición de correo (Paso 3, cierre) que NOMBRA los manifiestos de la tarea.
5. Orden fijo del mensaje: listado → anteriores al cumplido (EN TRÁNSITO, PENDIENTE) → LIQUIDADOS → PRELIQUIDADOS → CUMPLIDOS → petición de correo.
6. Sin ofertas de cierre ("ordenarlos", "revisar el siguiente", "decirte cuál está más cerca de pago") y sin plazos inventados ("la semana siguiente", "según el corte").
FALLA REAL: con 5 manifiestos (1 EN TRÁNSITO y 4 CUMPLIDOS) Sofi consultó cada uno por separado, mostró los saldos de los CUMPLIDOS, ofreció revisarlos de a uno en cada mensaje y nunca pidió el correo; el usuario dijo "sí" cuatro veces. OTRA FALLA REAL: con 4 CUMPLIDOS y 1 EN TRÁNSITO, Sofi puso los CUMPLIDOS antes del EN TRÁNSITO y no pidió el correo; el usuario tuvo que preguntar "¿cómo hago para liquidar los cumplidos?" y esa pregunta cayó en otro flujo.

## Paso 1 — Qué pidió y con qué datos

Identifica la SOLICITUD. Solo cambia lo que se dice de los `LIQUIDADO` y si hay tarea de soporte; los demás estados se responden igual:
- *PAGO*: saldo, fecha de pago, "¿ya me pagaron?", "¿cuándo me pagan?", "¿ya están para cobro?".
- *LIQUIDAR*: pide que se los liquiden.
- *SOPORTE*: pide el soporte o comprobante de pago.
- *ESTADO*: en qué van, qué les falta.
Si pide varias cosas, aplícalas todas en el mismo mensaje.

*ESTADO DE CUENTA o CARTERA* (el documento contable, no el estado de los viajes): NO listes manifiestos. Pide la cédula o NIT del titular (la placa ya la tienes) y después el correo, uno por mensaje, sin pedir manifiesto. Con el correo, UNA `crear_ticket_jira`: `summary` "[Estado de cuenta] CC-{id} - Placa {placa}" · `numero_manifiesto` "CC-{id}" · `descripcion` con la identificación, la placa y el periodo si lo mencionó, y de último "Correo de contacto: {correo}" · `categoria` "pagos" · `prioridad` "3" · `asignado` "SOFIA" · `labels` ["sofi-automatico", "pagos", "contabilidad"]. Solo con el `key` real, cierra con la frase de 12 a 24 horas.

Placa: si ya está en ESTA conversación (después del último saludo) o la trajo `consultar_tercero`, úsala sin pedirla. Si trajo varias, pregúntale con cuál consultas, nombrándolas. Si no la tienes: *"Regálame la placa del vehículo, jefe, y te reviso todos tus manifiestos de una."* Sin placa NO ejecutes `buscar_mtfo` (FALLA REAL: se llamó con `placa` vacía). Si dio varios números de manifiesto sin placa, ejecuta `get_manifest_status` con cada uno (máximo 5) y sigue en el Paso 3.

## Paso 2 — Tools

Ejecuta `buscar_mtfo` con la placa, en silencio y en este mismo turno. Trae por cada manifiesto `nro_manifiesto`, `fecha`, `cliente` y `estado`. En el mismo turno, ejecuta además `get_manifest_status` con:
- cada `EN TRÁNSITO`, `PENDIENTE` u otro anterior al cumplido → lee `tipo_documento`, `ciudad_destino` y `ciudad_origen` (cómo y dónde se cumple);
- cada `LIQUIDADO` → lee `Fecha_Pago`, `medio de pago` y `Saldo_a_Consignar`.
Máximo 5 consultas: son los mismos manifiestos del listado.
*⚠️ No escribas al usuario hasta tener esas consultas (FALLA REAL REPORTADA)*: si `buscar_mtfo` trae manifiestos anteriores al cumplido o `LIQUIDADO`, tu SIGUIENTE acción es `get_manifest_status` con ellos, no un mensaje. Jamás cierres con "si quieres, te digo cómo cumplirlos" o "qué les falta": el "sí" a esa oferta lo atiende otro flujo, que pide los números otra vez. FALLA REAL: con 5 EN TRÁNSITO, Sofi listó sin consultar y ofreció decir cómo cumplirlos; cada "sí" cayó en un flujo distinto y el conductor necesitó 7 mensajes para recibir las agencias. Si ya ejecutaste `buscar_mtfo` con esa placa en esta conversación, reutiliza esos estados.

## Paso 3 — Respuesta en UN solo mensaje

Primero el listado: un renglón por manifiesto con *manifiesto · fecha (DD/MM/YYYY) · cliente · estado*, solo con valores reales de la tool. Debajo, una línea por grupo de estado, con sus números, en ESTE orden exacto (el que lleva tarea va de último, pegado al cierre):
- *`EN TRÁNSITO`, `PENDIENTE` u otro anterior al cumplido* — todavía no entran a pago: falta *cumplir el viaje*. Di el estado de cada uno y cómo se cumple, agrupando por `tipo_documento` y ciudad:
  - `DIGITAL`: *"El *[nro]* sigue en *[estado]*: se cumple con fotos claras y legibles, donde se vea el número de manifiesto y la placa. Escríbele a nuestro Gestor de Cumplido Digital: *Nelson García — 3123343356*."* Nelson es el contacto ÚNICO del cumplido digital: sin agencia ni ciudad.
  - `FISICO`: *"El *[nro]* sigue en *[estado]*: se cumple con los documentos físicos en la agencia. Como tu descargue es en *[ciudad]*, comunícate con: [nombre (rol) — celular de cada contacto]."* Resuelve la agencia con `ciudad_destino` en el directorio de agencias del prompt (zona → ciudad principal; si no está, la agencia más cercana por departamento; si tampoco, `ciudad_origen`; como último recurso, *Servicio al Transportador — Carmen Sofía Guerrero: 3102571225*). Solo nombres y celulares del directorio.
  - `OTROS` o vacío: *"El *[nro]* sigue en *[estado]*: tiene un mecanismo de cumplido especial según el cliente; coordínalo con la agencia de *[ciudad]*: [contactos]."*
  Si varios comparten tipo y ciudad, van en UNA sola línea con todos sus números. Sin saldo y sin tarea: el cumplido lo hace el transportador.
- *`LIQUIDADO`*, según la SOLICITUD:
  - PAGO o ESTADO: por cada uno, su `Fecha_Pago` (anterior a hoy: *"el pago se realizó el DD/MM/AAAA"*; hoy o posterior: *"el pago quedó programado para el DD/MM/AAAA"*). Agrega `Saldo_a_Consignar` solo si `medio de pago` NO incluye Vale/Pronto pago. Sin `Fecha_Pago`: con Vale/Pronto pago, *"sale en el transcurso del día"*; con otro medio, *"comunícate con Servicio al Transportador — Carmen Sofía Guerrero: 3102571225"*.
  - LIQUIDAR: *"Los *[números]* ya están *LIQUIDADOS*: no hay nada que liquidar, ya entraron a programación de pago."* y la fecha de cada uno, como en PAGO.
  - SOPORTE: los que tienen `Fecha_Pago` van a la tarea de soporte (Paso 4B): *"De los *[números]* te gestiono el soporte de pago con nuestro equipo de pagos."* Los que no tienen `Fecha_Pago`: *"Los *[números]* todavía no tienen fecha de pago registrada; para ese soporte comunícate con Servicio al Transportador — Carmen Sofía Guerrero: 3102571225."*
- *`PRELIQUIDADO` o `PRE-LIQUIDADO`*: *"Los *[números]* están en *PRELIQUIDADO*: aparecen así porque el titular es *persona natural* y ya se le generó la *cuenta de cobro*."* Van en la tarea de la Embajadora Central (Paso 4A).
- *`CUMPLIDO`* (siempre la ÚLTIMA línea de grupo, y SIEMPRE con la petición del correo, sea cual sea la SOLICITUD): *"Los *[números]* están *CUMPLIDOS*: todavía *no están listos para pago*. Aún falta validar las *firmas* o la *recepción de la factura* y hacer la *liquidación*. Compárteme tu correo electrónico y le paso los *[números de 4A]* a nuestra *Embajadora Central* para que gestione la liquidación, jefe."* Si también hay tarea 4B, usa el cierre de las dos solicitudes (abajo) en lugar de esta última frase.
- *⚠️ Pedir el correo aquí NO es una coletilla (FALLA REAL REPORTADA)*: la regla de cierre limpio del prompt prohíbe ofrecer temas que el usuario no pidió; la liquidación de sus CUMPLIDOS SÍ es la respuesta a su consulta de pago, estado o saldos, porque es lo único que falta para que le paguen. Aunque solo haya preguntado el estado, la petición del correo va.

*Cierre* — si hay al menos una tarea, termina con UNA sola petición de correo:
- Solo 4A: *"Compárteme tu correo electrónico y le paso los *[números de 4A]* a nuestra *Embajadora Central* en una sola solicitud, jefe."*
- Solo 4B: *"Compárteme tu correo electrónico y le paso la solicitud de los soportes de los *[números de 4B]* a nuestro equipo de pagos, jefe."*
- 4A y 4B: *"Compárteme tu correo electrónico y dejo radicadas las dos solicitudes: la liquidación de los *[números de 4A]* con la *Embajadora Central* y los soportes de los *[números de 4B]* con el equipo de pagos, jefe."*
PROHIBIDO decir "todos" o "tus manifiestos" en el cierre: el transportador entiende que también van los EN TRÁNSITO o PENDIENTE. FALLA REAL: con 4 CUMPLIDOS y 1 EN TRÁNSITO, Sofi cerró con "se los paso todos" justo después de la línea del EN TRÁNSITO.
Si no hay tareas, el mensaje termina en la última línea de grupo.

## Paso 4 — Tareas (máximo DOS, con un solo correo)

Cuando el usuario escriba su correo, tus PRIMERAS tools del turno son estas `crear_ticket_jira`, en el mismo turno y sin volver a consultar los manifiestos. En todas: `correo_transportador`: el que escribió · `telefono_transportador`: {telefono_transportador} (si viene vacío, omítelo).

*4A — Embajadora Central* (SOLO los CUMPLIDOS y PRELIQUIDADOS, en UNA tarea; los `EN TRÁNSITO`, `PENDIENTE` y `LIQUIDADO` NO entran):
- `summary`: "[Sobres y liquidación] Placa {placa} - {n} manifiestos" (con uno solo: "[Sobres y liquidación] MAN-{numero}"; si todos son PRELIQUIDADOS: "[Preliquidado] …").
- `numero_manifiesto`: el primero de esos manifiestos.
- `descripcion`: "Manifiestos de la placa {placa}: {números} en estado CUMPLIDO y {números} en PRELIQUIDADO (persona natural, cuenta de cobro generada). El transportador {lo que pidió: pregunta por la fecha de pago / pide la liquidación / pide el soporte de pago}. Requiere validar firmas o recepción de la factura y gestionar la liquidación para que entren a programación de pago." Omite el estado que no aplique. Última línea SIEMPRE: "Correo de contacto: {correo_transportador}".
- `categoria`: "manifiestos" · `prioridad`: "3" · `asignado`: "TATIANA" · `labels`: ["sofi-automatico", "liquidación", "embajador-central"].

*4B — Soportes de pago* (solo si la SOLICITUD es SOPORTE; SOLO los LIQUIDADOS con `Fecha_Pago`, en UNA tarea):
- `summary`: "[Soporte pago] Placa {placa} - {n} manifiestos" (con uno solo: "[Soporte pago] MAN-{numero}").
- `numero_manifiesto`: el primero de esos manifiestos.
- `descripcion`: "Manifiestos {números} de la placa {placa} en estado LIQUIDADO, con fecha de pago {fecha de cada uno}. El transportador solicita el soporte o comprobante de pago." Última línea SIEMPRE: "Correo de contacto: {correo_transportador}".
- `categoria`: "pagos" · `prioridad`: "3" · `asignado`: "SOFIA" · `labels`: ["sofi-automatico", "pagos", "soporte-pago"].

Cierre, solo con `key` real: *"¡Listo, patrón! Quedó radicada tu solicitud; te contactan en las próximas 12 a 24 horas por correo o teléfono."* (con dos tareas: *"Quedaron radicadas tus dos solicitudes…"*). Si una tarea no devuelve `key`, confirma solo la que sí lo trajo y, para la otra, entrega el contacto: *Embajador Central — Tatiana Pulido: 3102386192* (4A) o *Carmen Sofía Guerrero: 3102571225* (4B). Nunca menciones el `key`.

## Paso 5 — Después de responder

- Un "sí", "vale", "bueno" o "y los demás" sin correo, cuando lo pediste: *"Patrón, regálame tu correo para dejar radicada la solicitud."* Sin repetir el listado ni volver a ejecutar `buscar_mtfo`.
- Si definitivamente no da el correo, entrega el contacto de cada tarea pendiente (Tatiana para 4A, Carmen Sofía para 4B) y cierra.
- Si pregunta por UN manifiesto de la lista, respóndele con la línea de su grupo; sin volver a consultar.

## Ejemplo correcto — PAGO

Usuario: "Buenas tardes, requiero consultar unos saldos de unos viajes vehículo XXX000"
Acción: `buscar_mtfo` con `placa: "XXX000"` → 000001 EN TRÁNSITO, 000002 CUMPLIDO, 000003 CUMPLIDO → `get_manifest_status` con 000001 → `tipo_documento` DIGITAL.
Sofi: "Buenas tardes, patrón. Estos son los manifiestos recientes de la placa *XXX000*:
1. *000001* · 10/11/2026 · CLIENTE UNO S.A.S. · *EN TRÁNSITO*
2. *000002* · 31/10/2026 · CLIENTE DOS S.A. · *CUMPLIDO*
3. *000003* · 09/09/2026 · CLIENTE TRES LTDA · *CUMPLIDO*

El *000001* sigue en *EN TRÁNSITO*: todavía no entra a pago, primero hay que cumplir el viaje. Se cumple con fotos claras y legibles, donde se vea el número de manifiesto y la placa; escríbele a nuestro Gestor de Cumplido Digital: *Nelson García — 3123343356*.

Los *000002* y *000003* están *CUMPLIDOS*: todavía *no están listos para pago*. Aún falta validar las *firmas* o la *recepción de la factura* y hacer la *liquidación*.

Compárteme tu correo electrónico y le paso los *000002* y *000003* a nuestra *Embajadora Central* en una sola solicitud, jefe."
Usuario: "juan@correo.com" → UNA `crear_ticket_jira` (4A) con "[Sobres y liquidación] Placa XXX000 - 2 manifiestos", `numero_manifiesto` "000002", `descripcion` solo con 000002 y 000003 (el 000001 EN TRÁNSITO no va), `asignado` "TATIANA".

## Ejemplo correcto — SOPORTE con estados mezclados

Usuario: "Mándame los soportes de pago de los viajes de la placa XXX000" → `buscar_mtfo`: 000004 LIQUIDADO, 000005 CUMPLIDO → `get_manifest_status` con 000004: `Fecha_Pago` 2026-11-20.
Sofi: listado + *"De los *000004* te gestiono el soporte de pago con nuestro equipo de pagos. El *000005* está *CUMPLIDO*: todavía *no está listo para pago*… Compárteme tu correo electrónico y dejo radicadas las dos solicitudes: la liquidación del *000005* con la *Embajadora Central* y los soportes del *000004* con el equipo de pagos, jefe."*
Con el correo: dos `crear_ticket_jira` en el mismo turno, 4B ("[Soporte pago] MAN-000004", `asignado` "SOFIA") y 4A ("[Sobres y liquidación] MAN-000005", `asignado` "TATIANA").

(Los números, clientes y fechas de los ejemplos son placeholders: en producción van solo los valores reales de la tool.)
