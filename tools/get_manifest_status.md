# `get_manifest_status`

✅ Activa · `POST` · timeout 20000 ms

## Descripción

Consulta un manifiesto: estado, datos del viaje y del pago. Necesita el número de manifiesto que dio el usuario o que devolvió `buscar_mtfo`. Úsala cuando el usuario pregunta por estado, saldo, pago o cumplimiento de ese manifiesto. No recibe placas.

## Parámetros

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `numero_manifiesto` | string | Sí | Número del manifiesto, solo dígitos (ej. 000000). Nunca una placa. |

## Endpoint

- **URL:** `https://n8n.oplcarga.com/webhook/8581b63d-b2fd-4283-966a-2eca0c5d0a49`
- **Headers:**
  - `Authorization`: `<secreto>`

## Uso en skills

- **Asignada a:** [estado_manifiesto](../skills/01-estado_manifiesto.md), [liquidacion_manifiesto](../skills/03-liquidacion_manifiesto.md), [manifiesto_cumplimiento](../skills/04-manifiesto_cumplimiento.md), [valor_facturar_manifiesto](../skills/05-valor_facturar_manifiesto.md), [cronograma_pagos](../skills/10-cronograma_pagos.md), [pendientes_pago](../skills/12-pendientes_pago.md), [pagos_descuentos_prestamos](../skills/13-pagos_descuentos_prestamos.md), [guias_devueltas_recepcion](../skills/24-guias_devueltas_recepcion.md), [pronto_pago_no_cancelado](../skills/34-pronto_pago_no_cancelado.md), [pagos_varios_manifiestos](../skills/35-pagos_varios_manifiestos.md)

## Metadatos

| Campo | Valor |
|---|---|
| id | `05e4758a-78a2-4d47-95ee-11f40227b39e` |
| agentId | `0daa08a5-24bd-46e7-8513-d8a0913e5438` |
| createdAt | 2026-06-02 15:38:37+00 |
| updatedAt | 2026-09-29 14:20:59.658426+00 |
