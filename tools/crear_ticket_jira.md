# `crear_ticket_jira`

✅ Activa · `POST` · timeout 50000 ms

## Descripción

Crea un ticket en Jira. `asignado` es obligatorio (sin él el ticket no se crea) y admite tres valores: "TATIANA" si el ticket lleva el label "embajador-central", "PORTCARGO" si lleva el label "portcargo" (pronto pago no cancelado o anticipo no recibido) y "SOFIA" en todos los demás; usa el que indica la skill y nunca escribas otro nombre. NUNCA la llames sin haber preguntado y recibido TODOS los datos que la skill activa pide para su ticket (manifiesto o placa, titular, los datos propios del caso y, de último, el correo): si falta uno, pregúntalo primero. Solo di que el caso quedó radicado si la respuesta trae un `key` real; sin `key` el ticket NO existe. CIERRE CON CORREO (en cualquier skill): si el usuario envía el correo y YA tienes los demás datos del ticket, esta es la PRIMERA tool del turno; no consultes otra antes ni pidas datos que ya dio. Si falta el manifiesto u otro dato, recibir el correo NO autoriza a crear el ticket: pregunta primero el que falta. El correo va en `correo_transportador`. `labels` es un array.

## Parámetros

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `labels` | array | No | Etiquetas que indica la habilidad. |
| `summary` | string | Sí | Título del caso, con el formato que indica la habilidad. |
| `asignado` | string | Sí | "TATIANA" si la etiqueta es embajador-central, "PORTCARGO" si es portcargo, "SOFIA" en los demás casos. La habilidad indica cuál. |
| `categoria` | string | No | Categoría de la solicitud que clasifica el tipo de novedad. Valores posibles: 'pagos', 'certificados', 'retrasos', 'daños', 'documentación', 'anticipos', 'manifiestos' |
| `prioridad` | string | No | "1" muy alta, "2" alta, "3" media, "4" baja. La habilidad indica cuál. |
| `descripcion` | string | Sí | Resumen del caso con los datos que pide la habilidad. Última línea: "Correo de contacto: {correo}". |
| `numero_manifiesto` | string | Sí | Número del manifiesto que dio el usuario o que se resolvió con buscar_mtfo. Si la habilidad indica otro valor (FE-{factura}, CC-{identificación} o vacío), usa ese. |
| `responsable_account_id` | string | No | OPCIONAL · Account ID de Jira del responsable (necesario para asignación formal) |
| `correo_transportador` | string | Sí | Correo que el usuario escribió o confirmó en esta conversación, copiado tal cual. Obligatorio. |
| `telefono_transportador` | string | No | Teléfono de "User reference" en WhatsApp Context, si "Reference type" es phone. Si no, omítelo. |

## Endpoint

- **URL:** `https://n8n.oplcarga.com/webhook/sofi-crear-ticket-webhook`
- **Headers:**
  - `Authorization`: `<secreto>`

## Uso en skills

- **Asignada a:** [estado_manifiesto](../skills/01-estado_manifiesto.md), [liquidacion_manifiesto](../skills/03-liquidacion_manifiesto.md), [anticipo_no_recibido](../skills/06-anticipo_no_recibido.md), [anticipo_fecha_soporte_ach](../skills/07-anticipo_fecha_soporte_ach.md), [anticipo_descuento_valor_menor](../skills/08-anticipo_descuento_valor_menor.md), [cronograma_pagos](../skills/10-cronograma_pagos.md), [pendientes_pago](../skills/12-pendientes_pago.md), [pagos_descuentos_prestamos](../skills/13-pagos_descuentos_prestamos.md), [facturacion_electronica_envio](../skills/15-facturacion_electronica_envio.md), [estado_factura_electronica](../skills/16-estado_factura_electronica.md), [documentos_viaje_solicitud](../skills/22-documentos_viaje_solicitud.md), [documentos_perdidos](../skills/23-documentos_perdidos.md), [guias_devueltas_recepcion](../skills/24-guias_devueltas_recepcion.md), [pronto_pago_no_cancelado](../skills/34-pronto_pago_no_cancelado.md), [pagos_varios_manifiestos](../skills/35-pagos_varios_manifiestos.md), [escalamiento_general](../skills/37-escalamiento_general.md)