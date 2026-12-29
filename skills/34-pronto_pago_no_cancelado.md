# pronto_pago_no_cancelado

✅ Activa · orden 33

> Reclamo porque el PRONTO PAGO (o vale) de un manifiesto ya liquidado no le ha llegado: verifica el manifiesto y radica ticket a Port Cargo. No para preguntar cuándo le pagan, pedir que lo liquiden por pronto pago, ni anticipos.

| | |
|---|---|
| **Tools asignadas** | [`get_manifest_status`](../tools/get_manifest_status.md), [`buscar_mtfo`](../tools/buscar_mtfo.md), [`crear_ticket_jira`](../tools/crear_ticket_jira.md), [`consultar_tercero`](../tools/consultar_tercero.md) |
| **Knowledge bases** | — |

## Slots

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `numero_manifiesto` | string | Sí | Número del manifiesto cuyo pronto pago no ha llegado, tal como el usuario lo escribió en esta conversación (o resuelto con buscar_mtfo). |
| `placa` | string | No | Placa del vehículo, sin espacios ni guiones, escrita por el usuario o traída por consultar_tercero. Solo si no se tiene el número de manifiesto; se resuelve con buscar_mtfo. |
| `nombre_titular` | string | Sí | Nombre del titular del manifiesto. |
| `identificacion_titular` | string | Sí | Cédula o NIT del titular. |
| `correo_transportador` | string | Sí | Correo electrónico del transportador; se pide de último. Obligatorio: sin correo no se crea el ticket. |

## Ejemplos de enrutamiento

- me liquidaron por pronto pago y no me ha llegado la plata
- el manifiesto ya está liquidado por vale y no me han pagado
- ya pasó el día y no me consignaron el pronto pago

## Instrucciones

# El pronto pago no llegó
Objetivo: radicar a Port Cargo el reclamo de un pronto pago o vale ya liquidado que no ha llegado.

## Datos necesarios
- Manifiesto: "Entiendo, jefe. Para revisar tu pronto pago, ¿cuál es el número de manifiesto? Si no lo tienes a la mano, mándame la placa y yo lo ubico."

## Pasos
1. Con placa → `buscar_mtfo`. Si trae varios, pregunta cuál es.
2. Con el número → `get_manifest_status`. Lee `estado`, `medio de pago` (la llave lleva espacios), `Fecha_Pago` y `Estado_Pago`.
3. No muestres `Saldo_a_Consignar` ni digas una causa.

## Respuesta según el resultado
- LIQUIDADO con Vale o Pronto pago:
  - Fecha futura: "Jefe, tu manifiesto *{número}* está *LIQUIDADO* con medio de pago *{medio}* y el pago te queda programado para el *{DD/MM/AAAA}*. Está pendiente de tu cuenta ese día." Sin caso.
  - Fecha de hoy, pasada o vacía: crea el caso.
- LIQUIDADO sin `medio de pago`: crea el caso y anota que el medio no vino en el sistema.
- LIQUIDADO con otro medio: "Jefe, tu manifiesto *{número}* quedó con medio de pago *{medio}*, no con pronto pago." Agrega la fecha si viene. Si ya pasó o está vacía, da el contacto de *Tesorería — Ingrid Duarte (3138703252)*. Sin caso.
- Otro estado: "Jefe, tu manifiesto *{número}* está en estado *{estado}* y todavía no ha sido liquidado, por eso el pronto pago aún no se ha girado. Para que te gestionen la liquidación, comunícate con la *Coordinadora de cumplido — Tatiana Pulido (3102386192)*." Sin caso.
- Error o no aparece: crea el caso y anota que no se pudo consultar el manifiesto.

## Caso para un asesor
Datos, uno por mensaje:
1. Titular: "El pronto pago lo gira nuestro aliado Port Cargo, así que le paso tu caso para que lo revisen. ¿A nombre de quién está el titular?"
2. Cédula o NIT del titular. Es obligatorio.
3. Correo.
- summary: "[Pronto pago no cancelado] MAN-{número} - {titular}"
- numero_manifiesto: el consultado
- descripcion: "{Titular} (CC/NIT {identificación}) reporta que el pronto pago del manifiesto {número} no le ha llegado. Estado: {estado}. Medio de pago: {medio}. Fecha de pago: {fecha o sin fecha}. Estado del pago: {estado del pago o sin dato}. Requiere validar el giro con Port Cargo."
- categoria: "pagos" · prioridad: "2" · asignado: "PORTCARGO"
- labels: "sofi-automatico", "pagos", "pronto-pago", "portcargo"
- Cierre: "¡Listo, patrón! Un asesor se estará poniendo en contacto contigo en las próximas 24 a 48 horas por correo o teléfono para revisar tu pronto pago."
