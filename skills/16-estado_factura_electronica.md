# estado_factura_electronica

✅ Activa · orden 15

> En qué estado va una factura electrónica YA enviada: aceptada, rechazada o pendiente. Usa el número de factura, el nombre y la identificación del remitente. NO para saber a qué correo enviarla, corregirla o pedir notas crédito, ni para el valor a facturar.

| | |
|---|---|
| **Tools asignadas** | [`consulta_felectronica`](../tools/consulta_felectronica.md), [`crear_ticket_jira`](../tools/crear_ticket_jira.md), [`consultar_tercero`](../tools/consultar_tercero.md) |
| **Knowledge bases** | — |

## Slots

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `n_documento` | string | Sí | Número de la factura como lo escribió el usuario, con su prefijo, en mayúsculas y sin espacios (ej. FE000). |
| `remitente` | string | Sí | Nombre completo del remitente o titular que emitió la factura. |
| `n_identificacion` | string | Sí | Cédula o NIT del remitente, en dígitos corridos sin puntos, comas ni guiones. |
| `correo_transportador` | string | No | Correo del transportador. Se pide solo si la factura sale ACEPTADA o si la tool falla. |

## Ejemplos de enrutamiento

- ¿Ya les llegó la factura electrónica que envié?
- ¿Por qué me rechazaron la factura FV000?
- La factura FE000, ¿cuándo la cancelan?

## Instrucciones

# Estado de una factura electrónica enviada
Objetivo: decir si la factura fue aceptada, rechazada o está pendiente, y qué sigue.

## Datos necesarios
Son datos de una consulta, así que estos tres se piden juntos:
"¡Claro que sí, patrón! Para validarte la factura, regálame estos 3 datos: el *número de la factura*, el *nombre completo del remitente* y su *cédula o NIT*, sin puntos ni guiones. No me envíes el archivo de la factura, solo esos datos."
- Si ya dio alguno, pide solo los que falten.
- Número de factura: como lo escribió, en mayúsculas y sin espacios, con su propio prefijo (FE, FV, FVE…) o sin prefijo.
- No pidas manifiesto, placa ni titular del viaje.

## Pasos
1. Con los tres datos → `consulta_felectronica`.
2. Responde según `estado`. La tool no devuelve fechas de pago: no des ninguna.

## Respuesta según el resultado
- ACEPTADA: "¡Bacán jefe! Tu factura *{factura}* fue *ACEPTADA* sin novedades. Para continuar con el proceso, regálame tu correo electrónico, patrón. Revísalo bien antes de enviarlo." Si preguntó por el pago, dile que es para que le confirmen la fecha del giro. Crea el caso A.
- RECHAZADA: "Patrón, tu factura *{factura}* aparece como *RECHAZADA*. Motivo: *{motivo}*. Para que te ayuden a corregirla, comunícate con *Carmen Sofía Guerrero (Servicio al Transportador) — 3102571225*." Si preguntó por el pago, agrega que una factura rechazada no entra a programación hasta que se corrija. Sin correo ni caso.
- PENDIENTE: "Jefe, tu factura está en estado *PENDIENTE* por revisión. En cuanto el área la procese se te notificará." Si preguntó por el pago, agrega que el giro no se programa hasta que quede aceptada. Sin caso.
- Error: dile que no fue posible consultarla y que un asesor la valida. Pide el correo y crea el caso B.

## Casos para un asesor
A. Aceptada
- summary: "[Factura electrónica aceptada] {factura} - {remitente}"
- descripcion: remitente, identificación, factura, validada como ACEPTADA sin novedades. Requiere continuar el proceso y, si preguntó, confirmar la fecha del giro.

B. No se pudo consultar
- summary: "[Consulta estado factura electrónica - fallo sistema] {factura}"
- descripcion: remitente, identificación, factura. "La consulta automática del estado no respondió. Requiere validación manual."

En ambos: numero_manifiesto: "FE-{solo los dígitos de la factura}" · categoria: "pagos" · prioridad: "3" · asignado: "TATIANA" · labels: "sofi-automatico", "facturación", "embajador-central" · Plazo: 12 a 24 horas.
