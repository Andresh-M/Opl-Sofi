# `buscar_mtfo`

✅ Activa · `POST` · timeout 21000 ms

## Descripción

Retorna los últimos  manifiestos asociados a una placa de vehículo, ordenados de más reciente a más antiguo SIEMPRE que el usuario dé una placa y pregunte por sus manifiestos o pendientes, debes llamar esta función antes de responder — nunca inventes manifiestos ni clientes. Úsala SOLO con una placa: 3 letras + 3 dígitos (ej. ABC123). Un número de solo dígitos (ej. 903788) es un número de manifiesto, NUNCA una placa: no lo envíes a esta función.

## Parámetros

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `placa` | string | Sí | Placa del vehículo: 3 letras + 3 dígitos, sin espacios ni guiones, en mayúsculas (ej. ABC123). Nunca un número de solo dígitos: eso es un manifiesto. |

## Endpoint

- **URL:** `https://n8n.oplcarga.com/webhook/a09710b1-e360-4510-9a94-8c85f552d4bc`
- **Headers:**
  - `Authorization`: `<secreto>`

## Uso en skills

- **Asignada a:** —
- **Mencionada en instrucciones de:** [estado_manifiesto](../skills/01-estado_manifiesto.md), [consultar_numero_manifiesto](../skills/02-consultar_numero_manifiesto.md), [liquidacion_manifiesto](../skills/03-liquidacion_manifiesto.md), [manifiesto_cumplimiento](../skills/04-manifiesto_cumplimiento.md), [valor_facturar_manifiesto](../skills/05-valor_facturar_manifiesto.md), [anticipo_no_recibido](../skills/06-anticipo_no_recibido.md), [anticipo_fecha_soporte_ach](../skills/07-anticipo_fecha_soporte_ach.md), [anticipo_descuento_valor_menor](../skills/08-anticipo_descuento_valor_menor.md), [sobre_anticipo](../skills/09-sobre_anticipo.md), [estado_programacion_pagos](../skills/11-estado_programacion_pagos.md), [pendientes_pago](../skills/12-pendientes_pago.md), [pagos_descuentos_prestamos](../skills/13-pagos_descuentos_prestamos.md), [facturacion_electronica_envio](../skills/15-facturacion_electronica_envio.md), [oferta_carga_nacional](../skills/20-oferta_carga_nacional.md), [documentos_viaje_solicitud](../skills/22-documentos_viaje_solicitud.md), [documentos_perdidos](../skills/23-documentos_perdidos.md), [guias_devueltas_recepcion](../skills/24-guias_devueltas_recepcion.md), [firma_digital_sobres](../skills/25-firma_digital_sobres.md), [ajustes_pendientes](../skills/26-ajustes_pendientes.md), [horarios_transito](../skills/30-horarios_transito.md), [direccion_cargue_descargue](../skills/32-direccion_cargue_descargue.md), [directorio_agencias](../skills/33-directorio_agencias.md), [pronto_pago_no_cancelado](../skills/34-pronto_pago_no_cancelado.md)

## Metadatos

| Campo | Valor |
|---|---|
| id | `e9288ffc-62f9-4384-bb8f-518d4831d5bd` |
| agentId | `0daa08a5-24bd-46e7-8513-d8a0913e5438` |
| createdAt | 2026-06-02 15:26:42+00 |
| updatedAt | 2026-09-29 14:20:59.658426+00 |
