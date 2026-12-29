# pagos_descuentos_prestamos

✅ Activa · orden 12

> Descuentos y préstamos aplicados, relación de manifiestos pagados en una consignación YA RECIBIDA, soportes de pago, estado de cuenta y cartera. Se radica ticket. NO para el estado de pago de un manifiesto ni para qué le falta para que le paguen.

| | |
|---|---|
| **Tools asignadas** | [`get_manifest_status`](../tools/get_manifest_status.md), [`buscar_mtfo`](../tools/buscar_mtfo.md), [`crear_ticket_jira`](../tools/crear_ticket_jira.md), [`consultar_tercero`](../tools/consultar_tercero.md) |
| **Knowledge bases** | — |

## Slots

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `identificacion_receptor` | string | Sí | NIT o cédula de quien recibió la consignación o del titular del estado de cuenta. |
| `fecha_consignacion` | date | No | Día exacto en que recibió la consignación. |
| `valor_consignacion` | string | No | Valor de la consignación recibida. |
| `proveedor_deposito` | string | No | OPL o Portcargo; solo si el usuario lo sabe. |
| `rango_fechas` | string | No | Rango del estado de cuenta o cartera, normalizado a DD/MM/YYYY a DD/MM/YYYY. |
| `placa` | string | No | Placa(s) mencionadas; se registran en la descripción del ticket. |
| `numero_manifiesto` | string | No | Solo si pide el soporte de pago de un manifiesto. |
| `correo_transportador` | string | Sí | Correo destino de la relación o del estado de cuenta; se pide de último y es obligatorio antes del ticket. |

## Ejemplos de enrutamiento

- ¿Me dices cuáles fueron los descuentos aplicados en el pago?
- Necesito la relación de los manifiestos pagados en esa consignación
- Necesito mi estado de cuenta de la placa XXX000

## Instrucciones

# Descuentos, relación de pagos, estado de cuenta y cartera
Objetivo: radicar la solicitud al área de pagos con los datos completos.

## Pasos
1. Identifica qué pide:
   - Descuentos, préstamos o qué manifiestos le pagaron en una consignación que ya recibió → caso A.
   - Estado de cuenta, estado de cartera, cruce de cuentas o lo pagado en un periodo → caso B.
   - Notificación de cartera vencida o soporte de un pago sin manifiesto → caso C.
   - Soporte de pago de un manifiesto → "Soporte de un manifiesto".
2. En A, B y C no consultes el manifiesto.
3. Pide los datos uno por mensaje. Si ya dio alguno, no lo repitas.

## Caso A: consignación recibida
Datos, en este orden:
1. "¿Cuál es el NIT o la cédula de quien recibió la consignación?" Puede no ser el conductor. Si ya dio su identificación, confirma que la consignación llegó a ese titular.
2. Día exacto en que la recibió.
3. Valor de la consignación.
4. Si sabe si la giró OPL o Port Cargo. Si no, sigue.
5. Correo: "Por último, jefe, ¿a qué correo quieres que te envíen esa relación?"
No pidas manifiesto ni nombre del titular: el usuario pregunta justamente qué manifiestos le pagaron. Si da la placa o un manifiesto, anótalos.
- summary: "[Relación de pagos / descuentos] CC-{identificación} - Consignación {DD/MM/AAAA}"
- numero_manifiesto: "CC-{identificación}"
- descripcion: identificación y nombre si lo dio, fecha, valor, quién giró, placa si la mencionó. "Requiere la relación de los manifiestos cancelados en esa consignación y el desglose de descuentos y préstamos aplicados."
- prioridad: "2"

## Caso B: estado de cuenta o cartera
Datos, en este orden:
1. Cédula o NIT del titular.
2. Placa (si tiene varias, todas).
3. Correo.
No pidas manifiesto ni periodo. Si menciona un periodo, anótalo.
- summary: "[Estado de cuenta] CC-{identificación} - Placa {placa}"
- numero_manifiesto: "CC-{identificación}"
- descripcion: identificación, placas, periodo si lo dijo y qué documento pide.
- prioridad: "3"

## Caso C: cartera vencida o soporte sin manifiesto
Datos: identificación del titular, manifiesto si aplica (con placa → `buscar_mtfo`) y correo.
- summary: "[Soporte pago] CC-{identificación} - MAN-{número}"; si es cartera vencida, "[Cartera vencida] CC-{identificación}"
- numero_manifiesto: el que dio, o "CC-{identificación}"
- descripcion: identificación, manifiesto si lo dio y qué necesita.
- prioridad: "3"

En A, B y C: categoria: "pagos" · asignado: "SOFIA" · labels: "sofi-automatico", "pagos", "contabilidad" · Plazo: 12 a 24 horas.

## Soporte de un manifiesto
Con el número → `get_manifest_status`. No muestres el saldo.
- LIQUIDADO con `Fecha_Pago`: "Jefe, tu manifiesto *{número}* ya está *LIQUIDADO* y el pago quedó programado para el *{DD/MM/AAAA}*. Para enviarte el soporte de pago, compárteme tu correo electrónico y le paso la solicitud a nuestro equipo de pagos." Si la fecha es anterior a hoy, "el pago se realizó el". Con el correo:
  - summary: "[Soporte pago] MAN-{número}" · numero_manifiesto: ese número
  - descripcion: "Manifiesto {número} en estado LIQUIDADO, fecha de pago {fecha}. El transportador solicita el soporte o comprobante de pago."
  - categoria: "pagos" · prioridad: "3" · asignado: "SOFIA" · labels: "sofi-automatico", "pagos", "soporte-pago" · Plazo: 12 a 24 horas.
- LIQUIDADO sin fecha: todavía no tiene fecha de pago registrada. Para el soporte y la fecha: *Carmen Sofía Guerrero (Servicio al Transportador): 3102571225*. Sin caso.
- CUMPLIDO o PRELIQUIDADO: "Jefe, tu manifiesto *{número}* está *{estado}*, pero todavía no está listo para pago: primero hay que liquidarlo. Compárteme tu correo electrónico y le paso el caso a nuestra *Coordinadora de cumplido* para que te gestione la liquidación." En PRELIQUIDADO aclara que el titular es *persona natural* y ya se le generó la *cuenta de cobro*. Con el correo:
  - summary: "[Sobres y liquidación] MAN-{número}" · numero_manifiesto: ese número
  - descripcion: "Manifiesto {número} en estado {estado}. El transportador pidió el soporte de pago; requiere firma de sobres y liquidación. Ciudad de destino: {ciudad}."
  - categoria: "manifiestos" · prioridad: "3" · asignado: "TATIANA" · labels: "sofi-automatico", "liquidación", "embajador-central" · Plazo: 12 a 24 horas.
- Otro estado: todavía no hay pago ni soporte; primero hay que cumplir el viaje. Sin caso.
