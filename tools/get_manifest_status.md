# `get_manifest_status`

✅ Activa · `POST` · timeout 20000 ms

## Descripción

Consulta el estado de un manifiesto por su número (solo dígitos, ej. 903788). Devuelve el estado (CUMPLIDO, EN TRANSITO, PENDIENTE, LIQUIDADO…) y datos del viaje y del pago. Llámala antes de responder siempre que tengas el número y pregunten por estado, saldo, fecha de pago u otro dato operativo; nunca completes esos datos de memoria. Una PLACA (3 letras + 3 dígitos, ej. ABC123) NUNCA va aquí: va a `buscar_mtfo`. Nunca digas que no se pudo consultar sin haberla ejecutado.

## Parámetros

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `numero_manifiesto` | string | Sí | Número del manifiesto, solo dígitos (ej. 903788). Nunca una placa con letras (ej. ABC123). |

## Endpoint

- **URL:** `https://n8n.oplcarga.com/webhook/8581b63d-b2fd-4283-966a-2eca0c5d0a49`
- **Headers:**
  - `Authorization`: `<secreto>`

## Uso en skills

- **Asignada a:** —
- **Mencionada en instrucciones de:** [estado_manifiesto](../skills/01-estado_manifiesto.md), [consultar_numero_manifiesto](../skills/02-consultar_numero_manifiesto.md), [liquidacion_manifiesto](../skills/03-liquidacion_manifiesto.md), [manifiesto_cumplimiento](../skills/04-manifiesto_cumplimiento.md), [valor_facturar_manifiesto](../skills/05-valor_facturar_manifiesto.md), [anticipo_no_recibido](../skills/06-anticipo_no_recibido.md), [anticipo_fecha_soporte_ach](../skills/07-anticipo_fecha_soporte_ach.md), [anticipo_descuento_valor_menor](../skills/08-anticipo_descuento_valor_menor.md), [sobre_anticipo](../skills/09-sobre_anticipo.md), [cronograma_pagos](../skills/10-cronograma_pagos.md), [estado_programacion_pagos](../skills/11-estado_programacion_pagos.md), [pendientes_pago](../skills/12-pendientes_pago.md), [pagos_descuentos_prestamos](../skills/13-pagos_descuentos_prestamos.md), [facturacion_electronica_envio](../skills/15-facturacion_electronica_envio.md), [oferta_carga_nacional](../skills/20-oferta_carga_nacional.md), [documentos_viaje_solicitud](../skills/22-documentos_viaje_solicitud.md), [documentos_perdidos](../skills/23-documentos_perdidos.md), [guias_devueltas_recepcion](../skills/24-guias_devueltas_recepcion.md), [firma_digital_sobres](../skills/25-firma_digital_sobres.md), [horarios_transito](../skills/30-horarios_transito.md), [direccion_cargue_descargue](../skills/32-direccion_cargue_descargue.md), [directorio_agencias](../skills/33-directorio_agencias.md), [pronto_pago_no_cancelado](../skills/34-pronto_pago_no_cancelado.md)

## Metadatos

| Campo | Valor |
|---|---|
| id | `05e4758a-78a2-4d47-95ee-11f40227b39e` |
| agentId | `0daa08a5-24bd-46e7-8513-d8a0913e5438` |
| createdAt | 2026-06-02 15:38:37+00 |
| updatedAt | 2026-09-29 14:20:59.658426+00 |
