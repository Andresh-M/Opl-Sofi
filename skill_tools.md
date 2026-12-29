# Relación Skills ↔ Tools

Fuente: el campo `tools` de [data/skills_export.json](data/skills_export.json) (2026-12-29). [data/agent_skill_tools.json](data/agent_skill_tools.json) es el export anterior de la plataforma: se actualiza cuando asignes las tools allí.

## Resumen por tool

| Tool | Skills | Cuáles |
|---|---|---|
| [`get_manifest_status`](tools/get_manifest_status.md) | 10 | [estado_manifiesto](skills/01-estado_manifiesto.md), [liquidacion_manifiesto](skills/03-liquidacion_manifiesto.md), [manifiesto_cumplimiento](skills/04-manifiesto_cumplimiento.md), [valor_facturar_manifiesto](skills/05-valor_facturar_manifiesto.md), [cronograma_pagos](skills/10-cronograma_pagos.md), [pendientes_pago](skills/12-pendientes_pago.md), [pagos_descuentos_prestamos](skills/13-pagos_descuentos_prestamos.md), [guias_devueltas_recepcion](skills/24-guias_devueltas_recepcion.md), [pronto_pago_no_cancelado](skills/34-pronto_pago_no_cancelado.md), [pagos_varios_manifiestos](skills/35-pagos_varios_manifiestos.md) |
| [`buscar_mtfo`](tools/buscar_mtfo.md) | 23 | [estado_manifiesto](skills/01-estado_manifiesto.md), [consultar_numero_manifiesto](skills/02-consultar_numero_manifiesto.md), [liquidacion_manifiesto](skills/03-liquidacion_manifiesto.md), [manifiesto_cumplimiento](skills/04-manifiesto_cumplimiento.md), [valor_facturar_manifiesto](skills/05-valor_facturar_manifiesto.md), [anticipo_no_recibido](skills/06-anticipo_no_recibido.md), [anticipo_fecha_soporte_ach](skills/07-anticipo_fecha_soporte_ach.md), [anticipo_descuento_valor_menor](skills/08-anticipo_descuento_valor_menor.md), [sobre_anticipo](skills/09-sobre_anticipo.md), [cronograma_pagos](skills/10-cronograma_pagos.md), [pendientes_pago](skills/12-pendientes_pago.md), [pagos_descuentos_prestamos](skills/13-pagos_descuentos_prestamos.md), [facturacion_electronica_envio](skills/15-facturacion_electronica_envio.md), [oferta_carga_nacional](skills/20-oferta_carga_nacional.md), [documentos_viaje_solicitud](skills/22-documentos_viaje_solicitud.md), [documentos_perdidos](skills/23-documentos_perdidos.md), [guias_devueltas_recepcion](skills/24-guias_devueltas_recepcion.md), [ajustes_pendientes](skills/26-ajustes_pendientes.md), [horarios_transito](skills/30-horarios_transito.md), [directorio_agencias](skills/33-directorio_agencias.md), [pronto_pago_no_cancelado](skills/34-pronto_pago_no_cancelado.md), [pagos_varios_manifiestos](skills/35-pagos_varios_manifiestos.md), [escalamiento_general](skills/37-escalamiento_general.md) |
| [`consulta_despachador`](tools/consulta_despachador.md) | 5 | [sobre_anticipo](skills/09-sobre_anticipo.md), [oferta_carga_nacional](skills/20-oferta_carga_nacional.md), [documentos_viaje_solicitud](skills/22-documentos_viaje_solicitud.md), [horarios_transito](skills/30-horarios_transito.md), [directorio_agencias](skills/33-directorio_agencias.md) |
| [`ajuste_mtfo`](tools/ajuste_mtfo.md) | 1 | [ajustes_pendientes](skills/26-ajustes_pendientes.md) |
| [`consulta_felectronica`](tools/consulta_felectronica.md) | 1 | [estado_factura_electronica](skills/16-estado_factura_electronica.md) |
| [`consulta_oferta`](tools/consulta_oferta.md) | 1 | [oferta_carga_nacional](skills/20-oferta_carga_nacional.md) |
| [`crear_ticket_jira`](tools/crear_ticket_jira.md) | 16 | [estado_manifiesto](skills/01-estado_manifiesto.md), [liquidacion_manifiesto](skills/03-liquidacion_manifiesto.md), [anticipo_no_recibido](skills/06-anticipo_no_recibido.md), [anticipo_fecha_soporte_ach](skills/07-anticipo_fecha_soporte_ach.md), [anticipo_descuento_valor_menor](skills/08-anticipo_descuento_valor_menor.md), [cronograma_pagos](skills/10-cronograma_pagos.md), [pendientes_pago](skills/12-pendientes_pago.md), [pagos_descuentos_prestamos](skills/13-pagos_descuentos_prestamos.md), [facturacion_electronica_envio](skills/15-facturacion_electronica_envio.md), [estado_factura_electronica](skills/16-estado_factura_electronica.md), [documentos_viaje_solicitud](skills/22-documentos_viaje_solicitud.md), [documentos_perdidos](skills/23-documentos_perdidos.md), [guias_devueltas_recepcion](skills/24-guias_devueltas_recepcion.md), [pronto_pago_no_cancelado](skills/34-pronto_pago_no_cancelado.md), [pagos_varios_manifiestos](skills/35-pagos_varios_manifiestos.md), [escalamiento_general](skills/37-escalamiento_general.md) |
| [`consultar_tercero`](tools/consultar_tercero.md) | 24 | [estado_manifiesto](skills/01-estado_manifiesto.md), [consultar_numero_manifiesto](skills/02-consultar_numero_manifiesto.md), [liquidacion_manifiesto](skills/03-liquidacion_manifiesto.md), [manifiesto_cumplimiento](skills/04-manifiesto_cumplimiento.md), [valor_facturar_manifiesto](skills/05-valor_facturar_manifiesto.md), [anticipo_no_recibido](skills/06-anticipo_no_recibido.md), [anticipo_fecha_soporte_ach](skills/07-anticipo_fecha_soporte_ach.md), [anticipo_descuento_valor_menor](skills/08-anticipo_descuento_valor_menor.md), [sobre_anticipo](skills/09-sobre_anticipo.md), [cronograma_pagos](skills/10-cronograma_pagos.md), [pendientes_pago](skills/12-pendientes_pago.md), [pagos_descuentos_prestamos](skills/13-pagos_descuentos_prestamos.md), [facturacion_electronica_envio](skills/15-facturacion_electronica_envio.md), [estado_factura_electronica](skills/16-estado_factura_electronica.md), [oferta_carga_nacional](skills/20-oferta_carga_nacional.md), [documentos_viaje_solicitud](skills/22-documentos_viaje_solicitud.md), [documentos_perdidos](skills/23-documentos_perdidos.md), [guias_devueltas_recepcion](skills/24-guias_devueltas_recepcion.md), [ajustes_pendientes](skills/26-ajustes_pendientes.md), [horarios_transito](skills/30-horarios_transito.md), [directorio_agencias](skills/33-directorio_agencias.md), [pronto_pago_no_cancelado](skills/34-pronto_pago_no_cancelado.md), [pagos_varios_manifiestos](skills/35-pagos_varios_manifiestos.md), [escalamiento_general](skills/37-escalamiento_general.md) |

## Matriz

● asignada a la skill

| Skill | `get_manifest_status` | `buscar_mtfo` | `consulta_despachador` | `ajuste_mtfo` | `consulta_felectronica` | `consulta_oferta` | `crear_ticket_jira` | `consultar_tercero` |
|---|---|---|---|---|---|---|---|---|
| [estado_manifiesto](skills/01-estado_manifiesto.md) | ● | ● |  |  |  |  | ● | ● |
| [consultar_numero_manifiesto](skills/02-consultar_numero_manifiesto.md) |  | ● |  |  |  |  |  | ● |
| [liquidacion_manifiesto](skills/03-liquidacion_manifiesto.md) | ● | ● |  |  |  |  | ● | ● |
| [manifiesto_cumplimiento](skills/04-manifiesto_cumplimiento.md) | ● | ● |  |  |  |  |  | ● |
| [valor_facturar_manifiesto](skills/05-valor_facturar_manifiesto.md) | ● | ● |  |  |  |  |  | ● |
| [anticipo_no_recibido](skills/06-anticipo_no_recibido.md) |  | ● |  |  |  |  | ● | ● |
| [anticipo_fecha_soporte_ach](skills/07-anticipo_fecha_soporte_ach.md) |  | ● |  |  |  |  | ● | ● |
| [anticipo_descuento_valor_menor](skills/08-anticipo_descuento_valor_menor.md) |  | ● |  |  |  |  | ● | ● |
| [sobre_anticipo](skills/09-sobre_anticipo.md) |  | ● | ● |  |  |  |  | ● |
| [cronograma_pagos](skills/10-cronograma_pagos.md) | ● | ● |  |  |  |  | ● | ● |
| [pendientes_pago](skills/12-pendientes_pago.md) | ● | ● |  |  |  |  | ● | ● |
| [pagos_descuentos_prestamos](skills/13-pagos_descuentos_prestamos.md) | ● | ● |  |  |  |  | ● | ● |
| [facturacion_electronica_envio](skills/15-facturacion_electronica_envio.md) |  | ● |  |  |  |  | ● | ● |
| [estado_factura_electronica](skills/16-estado_factura_electronica.md) |  |  |  |  | ● |  | ● | ● |
| [contenedores_citas](skills/19-contenedores_citas.md) |  |  |  |  |  |  |  |  |
| [oferta_carga_nacional](skills/20-oferta_carga_nacional.md) |  | ● | ● |  |  | ● |  | ● |
| [documentos_viaje_solicitud](skills/22-documentos_viaje_solicitud.md) |  | ● | ● |  |  |  | ● | ● |
| [documentos_perdidos](skills/23-documentos_perdidos.md) |  | ● |  |  |  |  | ● | ● |
| [guias_devueltas_recepcion](skills/24-guias_devueltas_recepcion.md) | ● | ● |  |  |  |  | ● | ● |
| [firma_digital_sobres](skills/25-firma_digital_sobres.md) |  |  |  |  |  |  |  |  |
| [ajustes_pendientes](skills/26-ajustes_pendientes.md) |  | ● |  | ● |  |  |  | ● |
| [emergencias_via](skills/29-emergencias_via.md) |  |  |  |  |  |  |  |  |
| [horarios_transito](skills/30-horarios_transito.md) |  | ● | ● |  |  |  |  | ● |
| [directorio_agencias](skills/33-directorio_agencias.md) |  | ● | ● |  |  |  |  | ● |
| [pronto_pago_no_cancelado](skills/34-pronto_pago_no_cancelado.md) | ● | ● |  |  |  |  | ● | ● |
| [pagos_varios_manifiestos](skills/35-pagos_varios_manifiestos.md) | ● | ● |  |  |  |  | ● | ● |
| [certificados_y_polizas](skills/39-certificados_y_polizas.md) |  |  |  |  |  |  |  |  |
| [fuera_de_alcance](skills/36-fuera_de_alcance.md) |  |  |  |  |  |  |  |  |
| [escalamiento_general](skills/37-escalamiento_general.md) |  | ● |  |  |  |  | ● | ● |
| [contacto_otras_areas](skills/38-contacto_otras_areas.md) |  |  |  |  |  |  |  |  |
