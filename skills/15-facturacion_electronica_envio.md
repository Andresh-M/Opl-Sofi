# facturacion_electronica_envio

✅ Activa · orden 14

> Correo oficial donde radicar la factura electrónica (aún no enviada), errores/notas crédito/refacturación de una factura ya emitida, y factura emitida hace tiempo sin pago girado. NO para saber en qué estado va la factura (aceptada/rechazada/recibida) ni el valor a facturar.

| | |
|---|---|
| **Tools asignadas** | [`buscar_mtfo`](../tools/buscar_mtfo.md), [`crear_ticket_jira`](../tools/crear_ticket_jira.md), [`consultar_tercero`](../tools/consultar_tercero.md) |
| **Knowledge bases** | — |

## Slots

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `numero_factura` | string | No | Número de la factura como lo escribió el usuario, con su propio prefijo (ej. FE000). Requerido para una novedad o una factura sin pago. |
| `numero_manifiesto` | string | No | Número del manifiesto asociado a la factura. Requerido para radicar ticket de novedad de facturación o de factura sin pago. |
| `placa` | string | No | Placa del vehículo, sin espacios ni guiones, escrita por el usuario o traída por consultar_tercero. Solo si no se tiene el número de manifiesto; se resuelve con buscar_mtfo. |
| `nombre_titular` | string | No | Nombre completo del titular/remitente/poseedor que emitió la factura. |
| `identificacion_titular` | string | No | Cédula o NIT del titular/remitente que emitió la factura. |
| `tipo_novedad` | string | No | Tipo de novedad de facturación: refacturación, nota crédito, diferencia de valor, ajuste posterior, con la diferencia exacta detectada. |
| `fecha_emision_factura` | date | No | Fecha aproximada de emisión de la factura, solo en el flujo de factura emitida sin pago aplicado. |
| `correo_transportador` | string | No | Correo electrónico del transportador, pedido de último antes de crear el ticket. No se pide en el flujo del correo de radicación. |

## Ejemplos de enrutamiento

- ¿Me regalas el correo donde debo enviar la factura electrónica?
- Necesito una nota crédito, me facturaron por más valor
- Emití la factura FE000 hace 20 días y no me han pagado

## Instrucciones

# Enviar o corregir una factura, o factura sin pago
Objetivo: dar el correo de radicación, o radicar la novedad o el reclamo de pago de una factura.

## Pasos
1. Identifica qué pide:
   - A qué correo envía una factura que aún no ha enviado → "Correo de radicación". Sin tools, sin datos y sin caso.
   - Corregir una factura emitida: error, nota crédito, refacturación o diferencia de valor → caso A.
   - Ya sabe que su factura fue aceptada y no le han pagado → caso B.
   - Si pregunta si ya la recibieron o en qué estado va, no le des los correos: dile que para validarla necesitas el número de la factura, el nombre del remitente y su identificación.
2. En A y B no consultes el manifiesto: es un dato del caso.

## Correo de radicación
Envía este mensaje completo:

Patrón, tu factura electrónica va a uno de estos dos correos, según la empresa que aparece en tu manifiesto: 🧾

- *OPL CARGA S.A.S* → 900068426@factureinbox.co
- *GHC TRANSPORTES S.A.S* → 900009272@factureinbox.co

Ojo con esto, jefe: adjunta siempre la carpeta *ZIP* que contenga la representación gráfica y el archivo *XML*. Toda factura enviada a un correo diferente será *rechazada* y no dará lugar a reclamación de pago ni de trámite.

- Si no sabe cuál empresa le aplica: aparece en su manifiesto u orden de cargue. No lo adivines.
- Esos son los dos únicos correos válidos. Si propone otro, corrígelo y repítelos.

## Caso A: novedad de una factura
Datos, uno por mensaje:
1. Número de la factura.
2. Manifiesto (con placa → `buscar_mtfo`; si trae varios, pregunta cuál es).
3. Nombre del titular o remitente.
4. Identificación del titular.
5. Qué hay que corregir y la diferencia exacta.
6. Correo.
- summary: "[Novedad facturación] {factura} - MAN-{número}"
- descripcion: factura, manifiesto, nombre e identificación, tipo de novedad y diferencia o error.
- prioridad: "3" · labels: "sofi-automatico", "facturación", "embajador-central"

## Caso B: factura aceptada y sin pago
Datos, uno por mensaje:
1. Manifiesto (con placa → `buscar_mtfo`).
2. Nombre del titular que emitió la factura.
3. Identificación del titular.
4. Número de la factura.
5. Fecha aproximada de emisión.
6. Correo.
- summary: "[Factura emitida sin pago] MAN-{número} - {factura}"
- descripcion: nombre, identificación, factura y fecha de emisión. "El transportador reporta que emitió la factura y aún no ha recibido el pago. Requiere cruce con la programación de Tesorería."
- prioridad: "2" · labels: "sofi-automatico", "pagos", "embajador-central"
- No prometas una fecha de pago ni afirmes que la factura no se ha pagado.

En ambos: numero_manifiesto el que dio o el que resolvió la placa · categoria: "pagos" · asignado: "TATIANA" · Plazo: 12 a 24 horas.
Escribe el número de factura como lo dio el usuario, con su propio prefijo (FE, FV, FVE…), sin cambiarlo ni repetirlo.
