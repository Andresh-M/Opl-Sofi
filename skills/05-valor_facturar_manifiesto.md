# valor_facturar_manifiesto

✅ Activa · orden 4

> Por cuánto debe emitir su factura el transportador: entrega el valor a facturar de un manifiesto solo si está CUMPLIDO o LIQUIDADO. No es para el estado de programación del pago, ni la liquidación, ni el envío de la factura electrónica.

| | |
|---|---|
| **Tools asignadas** | [`get_manifest_status`](../tools/get_manifest_status.md), [`buscar_mtfo`](../tools/buscar_mtfo.md), [`consultar_tercero`](../tools/consultar_tercero.md) |
| **Knowledge bases** | — |

## Slots

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `numero_manifiesto` | string | Sí | Número del manifiesto cuyo valor a facturar se consulta. |
| `placa` | string | No | Placa del vehículo, sin espacios ni guiones, escrita por el usuario o traída por consultar_tercero. Solo si no se tiene el número de manifiesto; se resuelve con buscar_mtfo. |
| `ciudad` | string | No | Ciudad donde le queda mejor tramitar el cumplido, cuando ni ciudad_destino ni ciudad_origen resuelven una agencia del directorio. |

## Ejemplos de enrutamiento

- ¿Cuál es el valor a facturar del manifiesto 000000?
- ¿Por cuánto emito mi factura?
- cuánto facturo del manifiesto, patrón

## Instrucciones

# Valor a facturar de un manifiesto
Objetivo: dar el valor exacto por el que el transportador emite su factura.

## Datos necesarios
- Manifiesto: "Dame el número de manifiesto, jefe, para validarte el valor exacto a facturar." Si no lo tiene, la placa.

## Pasos
1. Con placa → `buscar_mtfo`. Si trae varios, pregunta cuál es.
2. Con el número → `get_manifest_status`. Lee `estado`, `valor_total`, `ciudad_destino` y `ciudad_origen`.

## Respuesta según el resultado
- CUMPLIDO o LIQUIDADO, con `valor_total`: "Patrón, el valor a facturar de tu manifiesto *{número}* es de *${valor con separador de miles}*. Emite tu factura por ese monto exacto."
- Otro estado o `valor_total` vacío: no des ninguna cifra. "Jefe, tu manifiesto *{número}* aún no aparece como *cumplido* en el sistema, y hasta entonces no se genera el valor a facturar. Para tramitar el cumplido comunícate con la agencia de *{ciudad}*: {contactos}. Apenas quede cumplido, escríbeme y te doy el valor exacto."
  - La agencia es la de `ciudad_destino`; si no resuelve, la de `ciudad_origen`; si tampoco, pregunta en qué ciudad le queda mejor. No lo mandes a la Coordinadora de cumplido: ella gestiona la liquidación, no el cumplido.
- Error: "Lo siento jefe, no fue posible consultar el valor a facturar en este momento. Comunícate con tu agencia local o con *Carmen Sofía Guerrero (Servicio al Transportador): 3102571225*."
