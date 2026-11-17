# Relación Skills ↔ Tools

Fuentes: [data/agent_skill_tools.json](data/agent_skill_tools.json) (vínculos por id) y el campo `tools` de [data/skills_export.json](data/skills_export.json) (vínculos por nombre).

## Resumen por tool

| Tool | Vínculos en `agent_skill_tools` | Skills (según export) |
|---|---|---|
| [`consulta_despachador`](tools/consulta_despachador.md) | 6 | [consultar_numero_manifiesto](skills/02-consultar_numero_manifiesto.md), [sobre_anticipo](skills/09-sobre_anticipo.md), [oferta_carga_nacional](skills/20-oferta_carga_nacional.md), [documentos_viaje_solicitud](skills/22-documentos_viaje_solicitud.md), [horarios_transito](skills/30-horarios_transito.md), [direccion_cargue_descargue](skills/32-direccion_cargue_descargue.md), [directorio_agencias](skills/33-directorio_agencias.md) |
| [`consulta_felectronica`](tools/consulta_felectronica.md) | 1 | [estado_factura_electronica](skills/16-estado_factura_electronica.md) |

## Matriz

● asignada a la skill · ○ solo mencionada en sus instrucciones (disponible a nivel agente)

| Skill | `get_manifest_status` | `consulta_despachador` | `ajuste_mtfo` | `consulta_felectronica` | `crear_ticket_jira` | `consulta_fmtfo` | `buscar_mtfo` | `consulta_oferta` |
|---|---|---|---|---|---|---|---|---|
| [estado_manifiesto](skills/01-estado_manifiesto.md) | ○ |  |  |  | ○ |  | ○ |  |
| [consultar_numero_manifiesto](skills/02-consultar_numero_manifiesto.md) | ○ | ● | ○ |  |  |  | ○ |  |
| [liquidacion_manifiesto](skills/03-liquidacion_manifiesto.md) | ○ |  |  |  | ○ |  | ○ |  |
| [manifiesto_cumplimiento](skills/04-manifiesto_cumplimiento.md) | ○ |  |  |  |  |  | ○ |  |
| [valor_facturar_manifiesto](skills/05-valor_facturar_manifiesto.md) | ○ |  |  |  |  |  | ○ |  |
| [anticipo_no_recibido](skills/06-anticipo_no_recibido.md) | ○ |  |  |  | ○ |  | ○ |  |
| [anticipo_fecha_soporte_ach](skills/07-anticipo_fecha_soporte_ach.md) | ○ |  |  |  | ○ |  | ○ |  |
| [anticipo_descuento_valor_menor](skills/08-anticipo_descuento_valor_menor.md) | ○ |  | ○ |  | ○ |  | ○ |  |
| [sobre_anticipo](skills/09-sobre_anticipo.md) | ○ | ● |  |  | ○ |  | ○ |  |
| [cronograma_pagos](skills/10-cronograma_pagos.md) | ○ |  |  |  |  |  |  |  |
| [estado_programacion_pagos](skills/11-estado_programacion_pagos.md) | ○ |  |  |  | ○ |  | ○ |  |
| [pendientes_pago](skills/12-pendientes_pago.md) | ○ |  |  |  | ○ |  | ○ | ○ |
| [pagos_descuentos_prestamos](skills/13-pagos_descuentos_prestamos.md) | ○ |  |  |  | ○ |  | ○ |  |
| [pagos_datos_bancarios](skills/14-pagos_datos_bancarios.md) |  |  |  |  |  |  |  |  |
| [facturacion_electronica_envio](skills/15-facturacion_electronica_envio.md) | ○ |  |  | ○ | ○ |  | ○ |  |
| [estado_factura_electronica](skills/16-estado_factura_electronica.md) |  |  |  | ● | ○ |  |  |  |
| [certificados_tributarios](skills/17-certificados_tributarios.md) |  |  |  |  | ○ |  |  |  |
| [polizas_trayecto](skills/18-polizas_trayecto.md) |  |  |  |  |  |  |  |  |
| [contenedores_citas](skills/19-contenedores_citas.md) |  |  |  |  |  |  |  |  |
| [oferta_carga_nacional](skills/20-oferta_carga_nacional.md) | ○ | ● |  |  |  |  | ○ | ● |
| [carga_internacional](skills/21-carga_internacional.md) |  |  |  |  |  |  |  |  |
| [documentos_viaje_solicitud](skills/22-documentos_viaje_solicitud.md) | ○ | ● |  |  | ○ |  | ○ |  |
| [documentos_perdidos](skills/23-documentos_perdidos.md) | ○ |  |  |  | ○ |  | ○ |  |
| [guias_devueltas_recepcion](skills/24-guias_devueltas_recepcion.md) | ○ |  |  |  | ○ |  | ○ |  |
| [firma_digital_sobres](skills/25-firma_digital_sobres.md) | ○ |  |  |  | ○ |  | ○ |  |
| [ajustes_pendientes](skills/26-ajustes_pendientes.md) |  |  | ○ |  | ○ |  | ○ |  |
| [pqr_quejas](skills/27-pqr_quejas.md) |  |  |  |  |  |  |  |  |
| [vetos_sanciones](skills/28-vetos_sanciones.md) |  |  |  |  |  |  |  |  |
| [emergencias_via](skills/29-emergencias_via.md) |  |  |  |  |  |  |  |  |
| [horarios_transito](skills/30-horarios_transito.md) | ○ | ● |  |  |  |  | ○ |  |
| [vehiculos_equipos](skills/31-vehiculos_equipos.md) |  |  |  |  |  |  |  |  |
| [direccion_cargue_descargue](skills/32-direccion_cargue_descargue.md) | ○ | ● |  |  |  |  | ○ |  |
| [directorio_agencias](skills/33-directorio_agencias.md) | ○ | ● |  |  |  |  | ○ |  |
| [pronto_pago_no_cancelado](skills/34-pronto_pago_no_cancelado.md) | ○ |  |  |  | ○ |  | ○ |  |

## Vínculos crudos (`agent_skill_tools`)

El export de skills no incluye el id de cada skill, por eso aquí se listan por id.

| skillId | toolId |
|---|---|
| `23ed4140-0625-47a1-ac07-08b561bbb1a7` | `0a117647-4e45-4117-a7e5-ee2b28fa614f` (consulta_despachador) |
| `f9467f62-dd01-4856-a146-26ef7e8e01d8` | `0a117647-4e45-4117-a7e5-ee2b28fa614f` (consulta_despachador) |
| `82403e2e-1574-4fa4-a377-cb685260ad40` | `0a117647-4e45-4117-a7e5-ee2b28fa614f` (consulta_despachador) |
| `4a7e80cf-996e-449a-88d3-61bed1551787` | `0a117647-4e45-4117-a7e5-ee2b28fa614f` (consulta_despachador) |
| `467232d4-ed23-408a-aae4-badfbfdc45f5` | `293d0b4e-37fd-4ea7-97c2-f9c70c38f54e` (consulta_felectronica) |
| `5055bf65-d1eb-4427-94cf-ad682685c6ec` | `0a117647-4e45-4117-a7e5-ee2b28fa614f` (consulta_despachador) |
| `54157e29-4a67-4b06-975c-b7a3e505d690` | `0a117647-4e45-4117-a7e5-ee2b28fa614f` (consulta_despachador) |
