# `crear_ticket_jira`

✅ Activa · `POST` · timeout 50000 ms

## Descripción

Crea un ticket en Jira. `asignado` es obligatorio (sin él el ticket no se crea) y admite tres valores: "TATIANA" si el ticket lleva el label "embajador-central", "PORTCARGO" si lleva el label "portcargo" (pronto pago no cancelado o anticipo no recibido) y "SOFIA" en todos los demás; usa el que indica la skill y nunca escribas otro nombre. NUNCA la llames sin haber preguntado y recibido TODOS los datos que la skill activa pide para su ticket (manifiesto o placa, titular, los datos propios del caso y, de último, el correo): si falta uno, pregúntalo primero. Solo di que el caso quedó radicado si la respuesta trae un `key` real; sin `key` el ticket NO existe. CIERRE CON CORREO (en cualquier skill): si el usuario envía el correo y YA tienes los demás datos del ticket, esta es la PRIMERA tool del turno; no consultes otra antes ni pidas datos que ya dio. Si falta el manifiesto u otro dato, recibir el correo NO autoriza a crear el ticket: pregunta primero el que falta. El correo va en `correo_transportador`. `labels` es un array.

## Parámetros

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `labels` | array | No | Array de etiquetas para clasificar el ticket. Si se omite, se aplica ['sofi-automatico'] por defecto. Ej: ['sofi-automatico', 'transporte', 'urgente'] Debe ser un array JSON de textos, nunca un solo texto con comas. |
| `summary` | string | Sí | Título del ticket. Formato recomendado: '[Tipo de novedad] Descripción breve - Empresa'. Ej: '[Novedad MAN-98765] Retraso en despacho - TransCargo Ltda' |
| `asignado` | string | Sí | OBLIGATORIO · Responsable asignado del ticket. Solo tres valores literales: "TATIANA" cuando el ticket es para el Embajador Central o la Coordinadora de Cumplido y Liquidaciones (labels incluye "embajador-central"); "PORTCARGO" cuando es un pronto pago no cancelado o un anticipo no recibido (labels incluye "portcargo"); "SOFIA" en todos los demás casos. Copia el valor que indica la skill. Nunca envíes "HAMILTON" ni otro nombre: el sistema reparte automáticamente los tickets de "SOFIA" entre Sofía y Hamilton. Si se omite este campo, el sistema de creación de tickets responde 200 OK pero con el cuerpo vacío y el ticket NO se crea, aunque parezca exitoso. |
| `categoria` | string | No | Categoría de la solicitud que clasifica el tipo de novedad. Valores posibles: 'pagos', 'certificados', 'retrasos', 'daños', 'documentación', 'anticipos', 'manifiestos' |
| `prioridad` | string | No | OPCIONAL · Nivel de urgencia del ticket. Valores: '1' (Highest), '2' (High), '3' (Medium), '4' (Low). Default: 'media |
| `descripcion` | string | Sí | Descripción detallada del problema capturada durante la conversación. Incluir: qué ocurrió, cuándo, quién reportó y qué acción se espera. Última línea SIEMPRE: "Correo de contacto: {correo}". Texto simple, sin símbolos decorativos. |
| `numero_manifiesto` | string | Sí | OBLIGATORIO: número del manifiesto escrito por el usuario en ESTA conversación o resuelto con buscar_mtfo a partir de la placa que él escribió. Si aún no lo tienes, NO llames la tool: pregúntalo primero ("¿cuál es el número de manifiesto? Si no lo tienes a la mano, mándame la placa"). Nunca lo envíes vacío, como "N/A" o "pendiente", ni pongas en su lugar la placa, la cédula o un número de ejemplo. Única excepción: cuando la skill indica expresamente otro valor (FE-{factura}, CC-{cédula} o vacío). |
| `responsable_account_id` | string | No | OPCIONAL · Account ID de Jira del responsable (necesario para asignación formal) |
| `correo_transportador` | string | Sí | OBLIGATORIO y NUNCA vacío: correo electrónico que el transportador escribió en ESTA conversación en respuesta a tu pregunta, copiado tal cual. Si todavía no lo tienes, NO llames esta tool: pregúntale el correo primero. Nunca inventes, completes ni corrijas un correo. |
| `telefono_transportador` | string | No | Valor de {telefono_transportador} del contexto embebido, en formato internacional sin espacios (ej. 573001234567). Si la variable viene vacía y el usuario no lo dio, omite este campo; nunca lo inventes. |

## Endpoint

- **URL:** `https://n8n.oplcarga.com/webhook/sofi-crear-ticket-webhook`
- **Headers:**
  - `Authorization`: `<secreto>`

## Uso en skills

- **Asignada a:** —
- **Mencionada en instrucciones de:** [estado_manifiesto](../skills/01-estado_manifiesto.md), [liquidacion_manifiesto](../skills/03-liquidacion_manifiesto.md), [anticipo_no_recibido](../skills/06-anticipo_no_recibido.md), [anticipo_fecha_soporte_ach](../skills/07-anticipo_fecha_soporte_ach.md), [anticipo_descuento_valor_menor](../skills/08-anticipo_descuento_valor_menor.md), [sobre_anticipo](../skills/09-sobre_anticipo.md), [estado_programacion_pagos](../skills/11-estado_programacion_pagos.md), [pendientes_pago](../skills/12-pendientes_pago.md), [pagos_descuentos_prestamos](../skills/13-pagos_descuentos_prestamos.md), [facturacion_electronica_envio](../skills/15-facturacion_electronica_envio.md), [estado_factura_electronica](../skills/16-estado_factura_electronica.md), [certificados_tributarios](../skills/17-certificados_tributarios.md), [documentos_viaje_solicitud](../skills/22-documentos_viaje_solicitud.md), [documentos_perdidos](../skills/23-documentos_perdidos.md), [guias_devueltas_recepcion](../skills/24-guias_devueltas_recepcion.md), [firma_digital_sobres](../skills/25-firma_digital_sobres.md), [ajustes_pendientes](../skills/26-ajustes_pendientes.md), [pronto_pago_no_cancelado](../skills/34-pronto_pago_no_cancelado.md)

## Metadatos

| Campo | Valor |
|---|---|
| id | `ab571168-4549-4868-be1e-b014a3389840` |
| agentId | `0daa08a5-24bd-46e7-8513-d8a0913e5438` |
| createdAt | 2026-06-02 15:34:58+00 |
| updatedAt | 2026-09-29 21:47:42.852253+00 |
