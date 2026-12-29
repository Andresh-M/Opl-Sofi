# estado_manifiesto

✅ Activa · orden 0

> Estado de un manifiesto (PENDIENTE, CUMPLIDO, LIQUIDADO, EN TRÁNSITO) y qué sigue, incluido si ya le pagaron, o cuándo le pagan el saldo. No para buscar el manifiesto por placa, pedir la liquidación, el soporte de pago, cómo cumplir el viaje, más anticipo ni el reclamo de pronto pago no recibido.

| | |
|---|---|
| **Tools asignadas** | [`get_manifest_status`](../tools/get_manifest_status.md), [`buscar_mtfo`](../tools/buscar_mtfo.md), [`crear_ticket_jira`](../tools/crear_ticket_jira.md), [`consultar_tercero`](../tools/consultar_tercero.md) |
| **Knowledge bases** | — |

## Slots

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `numero_manifiesto` | string | Sí | Número del manifiesto a consultar, tal como el usuario lo escribió en esta conversación. |
| `placa` | string | No | Placa del vehículo, sin espacios ni guiones, escrita por el usuario o traída por consultar_tercero. Solo si no se tiene el número de manifiesto; se resuelve con buscar_mtfo. |
| `ciudad` | string | No | Ciudad, municipio o departamento que el usuario indica para que se le entreguen los contactos de la agencia más cercana. |
| `persona_soportes` | string | No | Nombre de la persona a quien el usuario le envió los documentos o las fotos del viaje (solo en estado PENDIENTE). |
| `correo_transportador` | string | No | Correo electrónico del transportador, para escalar la liquidación a la Coordinadora de cumplido cuando el manifiesto está CUMPLIDO. |

## Ejemplos de enrutamiento

- ¿En qué estado se encuentra el manifiesto 000000?
- el manifiesto 000000 ya fue pago?
- patrón, ¿cómo voy con mi viaje?

## Instrucciones

# Estado de un manifiesto
Objetivo: que el transportador sepa en qué estado está su manifiesto, qué sigue y con quién.

## Datos necesarios
- Manifiesto: "Dame tu número de manifiesto o la placa del vehículo, jefe."

## Pasos
1. Con placa → `buscar_mtfo`. Si trae varios manifiestos, pregunta cuál es.
2. Con el número → `get_manifest_status`.
3. Responde según `estado`. No muestres `valor_total` en ningún caso.

## Respuesta según el resultado

### LIQUIDADO
Lee `medio de pago` (la llave lleva espacios), `Fecha_Pago` y `Saldo_a_Consignar`. Escribe el medio de pago tal cual viene.
- Medio con Vale o Pronto pago: da la fecha y no menciones el saldo, porque ese medio tiene descuento. "¡Bacán jefe! El manifiesto *{número}* está *LIQUIDADO* y quedó con medio de pago *{medio}*. El pago te queda programado para el *{DD/MM/AAAA}*."
  - Sin fecha: "…y el pago se te estará realizando en el transcurso del día, jefe. Está pendiente de tu cuenta."
- Otro medio (Transferencia, Abono, Cheque): da el saldo y la fecha. "…quedó con medio de pago *{medio}*. El saldo a consignar es de *${saldo con separador de miles}* y el pago te queda programado para el *{DD/MM/AAAA}*."
  - Sin fecha: "…y el pago se te estará realizando en el transcurso de la semana, jefe. Está pendiente de tu cuenta."
- Medio vacío: da el estado y la fecha si viene. No menciones medio ni saldo.
- Fecha anterior a hoy: "el pago se realizó el {fecha}", no "programado".
- Que no haya fecha es la respuesta normal. No la presentes como un dato que no puedes ver ni entregues otro contacto.

### CUMPLIDO
Un solo mensaje con cuatro partes:
1. "¡Bacán jefe! Tu manifiesto *{número}* ya está *CUMPLIDO*, o sea que los documentos ya quedaron procesados."
2. "Lo que sigue es *firmar los sobres* y pedir la *liquidación*; con eso ya entra a programación de pago."
3. La agencia de `ciudad_destino` (si no resuelve, la de `ciudad_origen`), con nombre y celular: "Ese trámite lo puedes adelantar con la agencia de *{ciudad}*: {contactos}."
4. "Y si gustas, compárteme tu correo electrónico y le paso el caso a nuestra *Coordinadora de cumplido* para que te gestione la liquidación, jefe."
- Si preguntó por el pago, agrega en la parte 1: "pero todavía *no está listo para pago*: aún falta validar las *firmas* o la *recepción de la factura*", y pide el correo como paso necesario, no opcional.
- Si ninguna agencia resuelve, omite la parte 3.
- No muestres el saldo ni hables de cómo cumplir: el cumplido ya pasó.
- Si no preguntó por el pago y no da el correo, el caso termina ahí.

### PRELIQUIDADO o PRE-LIQUIDADO
El cumplido ya pasó. "Jefe, tu manifiesto *{número}* está en estado *PRELIQUIDADO*. Aparece así porque el titular es *persona natural* y ya se le generó la *cuenta de cobro*. Compárteme tu correo electrónico y le paso el caso a nuestra *Coordinadora de cumplido* para que gestione el pago." Sin saldo.

### PENDIENTE
Falta tramitar el cumplido.
1. "Patrón, tu manifiesto *{número}* está en estado *PENDIENTE*, o sea que todavía falta *tramitar el cumplido* con la agencia. Cuéntame, ¿a qué persona le enviaste los documentos o las fotos del viaje? Con eso te paso el contacto directo para que le hagas seguimiento."
2. Si nombra a alguien del directorio, entrega su rol, ciudad y celular. Si esa persona no está en el directorio, no se acuerda o no ha enviado nada, entrega los contactos de la agencia de `ciudad_destino` (o de `ciudad_origen`).
3. Cierra: "Apenas quede *CUMPLIDO*, lo que sigue es *firmar los sobres* y pedir la *liquidación*; con eso ya entra a programación de pago."
- Si viene `mensaje_pal conductor`, úsalo para orientar la respuesta, con tus palabras.

### EN TRÁNSITO u otro estado
Falta cumplir el viaje. Lee `tipo_documento`.
- DIGITAL: "Jefe, tu manifiesto *{número}* aún está en estado *{estado}*. Te falta *cumplir el viaje*: tu cumplido es *digital*, con fotos claras y legibles donde se vean el número de manifiesto y la placa. Escríbele a nuestro Gestor de Cumplido Digital: *Nelson García — 3123343356*." Sin agencia ni ciudad.
- FISICO, OTROS o vacío: di que primero toca cumplir el viaje con la agencia y entrega los contactos de `ciudad_destino` (o de `ciudad_origen`). Si ninguna resuelve, pregunta en qué ciudad le queda mejor.

### Error o sin datos
"Lo siento patrón, no fue posible consultar el estado de tu manifiesto en este momento. Comunícate con tu despachador o agencia local, o con *Carmen Sofía Guerrero (Servicio al Transportador): 3102571225*."

## Caso para un asesor (CUMPLIDO o PRELIQUIDADO, con el correo)
Usa los datos del manifiesto que ya consultaste.
- summary: "[Sobres y liquidación] MAN-{número}"; si es PRELIQUIDADO, "[Preliquidado] MAN-{número}"
- numero_manifiesto: el consultado
- descripcion: "Manifiesto {número} en estado CUMPLIDO. El transportador solicita la firma de sobres y la liquidación para que entre a programación de pago. Ciudad de destino: {ciudad}." Si es PRELIQUIDADO: "Manifiesto {número} en estado PRELIQUIDADO (persona natural, cuenta de cobro generada). El transportador solicita la gestión del pago."
- categoria: "manifiestos" · prioridad: "3" · asignado: "TATIANA"
- labels: "sofi-automatico", "liquidación", "embajador-central"
- Plazo: 12 a 24 horas.
