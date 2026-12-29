# liquidacion_manifiesto

✅ Activa · orden 2

> Pide que le LIQUIDEN un manifiesto, incluido "liquidar por pronto pago", o pide el soporte de pago de uno ya LIQUIDADO. NO para saber en qué estado va, qué le falta para que le paguen, ni para reclamar un pronto pago que no llegó.

| | |
|---|---|
| **Tools asignadas** | [`get_manifest_status`](../tools/get_manifest_status.md), [`buscar_mtfo`](../tools/buscar_mtfo.md), [`crear_ticket_jira`](../tools/crear_ticket_jira.md), [`consultar_tercero`](../tools/consultar_tercero.md) |
| **Knowledge bases** | — |

## Slots

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `numero_manifiesto` | string | Sí | Número del manifiesto a liquidar. |
| `placa` | string | No | Placa del vehículo, sin espacios ni guiones, escrita por el usuario o traída por consultar_tercero. Solo si no se tiene el número de manifiesto; se resuelve con buscar_mtfo. |
| `nombre_titular` | string | Sí | Nombre del titular o poseedor del vehículo. |
| `identificacion_titular` | string | Sí | Cédula o NIT del titular. |
| `correo_transportador` | string | No | Correo electrónico del transportador; se pide de último. Obligatorio: sin correo no se crea el ticket. |
| `pronto_pago` | boolean | No | true si el transportador pide expresamente que la liquidación sea por PRONTO PAGO; se registra en la descripción del ticket. |

## Ejemplos de enrutamiento

- Ayúdame liquidando por pronto pago el manifiesto 000000
- ¿Con quién liquido el manifiesto?
- Necesito las liquidaciones del manifiesto 000000 y el soporte de pago

## Instrucciones

# Liquidar un manifiesto y soporte de pago
Objetivo: radicar la liquidación de un manifiesto cumplido, o el soporte de pago de uno ya liquidado.

## Datos necesarios
- Manifiesto: "¡Claro que sí jefe! Para que te gestionen la liquidación, ¿cuál es tu número de manifiesto? Si no lo tienes a la mano, mándame la placa y yo lo ubico."
- Los demás datos se piden solo si el estado lo permite (ver abajo).

## Pasos
1. Con placa → `buscar_mtfo`. Si trae varios, pregunta cuál es.
2. Con el número → `get_manifest_status`, antes de pedir cualquier otro dato.
3. Responde según `estado`. No muestres saldo ni `valor_total`.

Si tu mensaje anterior ofreció pasarle un manifiesto CUMPLIDO o PRELIQUIDADO a la Coordinadora de cumplido y el usuario responde con su correo, el caso ya está completo: crea el caso B, sin pedir titular ni cédula y sin volver a consultar.

## Respuesta según el resultado

### CUMPLIDO o PRELIQUIDADO
- Pidió liquidar: pide, uno por mensaje, nombre del titular, identificación del titular y correo. Recuérdale que los *sobres firmados* deben estar completos. Crea el caso A.
- Pidió el soporte de pago: "Jefe, tu manifiesto *{número}* está *CUMPLIDO*, pero todavía no está listo para pago: primero hay que liquidarlo. Compárteme tu correo electrónico y le paso el caso a nuestra *Coordinadora de cumplido* para que te gestione la liquidación." Crea el caso B.
- Si es PRELIQUIDADO, dilo así y explica que aparece de esa forma porque el titular es *persona natural* y ya se le generó la *cuenta de cobro*. No falta cumplir.

### LIQUIDADO
- Pidió liquidar: "Jefe, tu manifiesto *{número}* ya está *LIQUIDADO*: no hay nada pendiente por liquidar, ya entró a programación de pago."
- Pidió el soporte de pago, según `Fecha_Pago`:
  - Con fecha: "Jefe, tu manifiesto *{número}* ya está *LIQUIDADO* y el pago quedó programado para el *{DD/MM/AAAA}*. Para enviarte el soporte de pago, compárteme tu correo electrónico y le paso la solicitud a nuestro equipo de pagos." Si la fecha es anterior a hoy, di "el pago se realizó el". Si viene `medio de pago`, puedes nombrarlo. Crea el caso C.
  - Sin fecha: "Jefe, tu manifiesto *{número}* ya está *LIQUIDADO*, pero todavía no tiene fecha de pago registrada. Para el soporte y la fecha de ese pago, comunícate con *Carmen Sofía Guerrero (Servicio al Transportador): 3102571225*." Sin caso.

### PENDIENTE, EN TRÁNSITO u otro
Aún no se puede liquidar: falta cumplir el viaje. Sin caso y sin pedir más datos.
"Jefe, para liquidar primero hay que *cumplir el viaje*. Tu manifiesto *{número}* aún está en estado *{estado}*." Sigue según `tipo_documento`:
- DIGITAL: se cumple con fotos claras y legibles, donde se vean el número de manifiesto y la placa. Contacto: *Nelson García (Gestor de Cumplido Digital) — 3123343356*.
- FISICO: documentos físicos en la agencia de `ciudad_destino`, con sus contactos.
- OTROS o vacío: mecanismo especial según el cliente; se coordina con la agencia de `ciudad_destino`, con sus contactos.
- Si la ciudad no resuelve, pregunta en cuál le queda mejor.
Cierra: "Apenas quede cumplido, vuelves y seguimos con la liquidación."

### Error o sin datos
"Lo siento patrón, no fue posible validar el estado de tu manifiesto en este momento. Comunícate con *Carmen Sofía Guerrero (Servicio al Transportador): 3102571225*."

## Casos para un asesor

A. Liquidación
- summary: "[Liquidación manifiesto] MAN-{número} - {titular}"
- numero_manifiesto: el consultado
- descripcion: titular, identificación, manifiesto, estado y solicitud de liquidar el viaje. Indica si dijo que ya tiene los sobres firmados y si pidió PRONTO PAGO.
- categoria: "manifiestos" · prioridad: "3" · asignado: "TATIANA"
- labels: "sofi-automatico", "liquidación", "embajador-central"
- Plazo: 24 a 48 horas.

B. Sobres y liquidación (solo con el correo)
- summary: "[Sobres y liquidación] MAN-{número}"; si es PRELIQUIDADO, "[Preliquidado] MAN-{número}"
- numero_manifiesto: el consultado
- descripcion: "Manifiesto {número} en estado {estado}. Requiere firma de sobres y liquidación para que entre a programación de pago. Ciudad de destino: {ciudad}."
- categoria: "manifiestos" · prioridad: "3" · asignado: "TATIANA"
- labels: "sofi-automatico", "liquidación", "embajador-central"
- Plazo: 12 a 24 horas.

C. Soporte de pago (solo con el correo; LIQUIDADO y con fecha)
- summary: "[Soporte pago] MAN-{número}"
- numero_manifiesto: el consultado
- descripcion: "Manifiesto {número} en estado LIQUIDADO, fecha de pago {fecha}. El transportador solicita el soporte o comprobante de pago."
- categoria: "pagos" · prioridad: "3" · asignado: "SOFIA"
- labels: "sofi-automatico", "pagos", "soporte-pago"
- Cierre: "Listo, jefe. Ya quedó radicada tu solicitud del soporte de pago; te lo envían a tu correo en un plazo de 12 a 24 horas."
