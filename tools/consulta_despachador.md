# `consulta_despachador`

✅ Activa · `POST` · timeout 20000 ms

## Descripción

Devuelve la ciudad de origen y la de destino de un manifiesto, para saber qué agencia lo atiende. Necesita el número de manifiesto. No sirve para estado, saldo ni fechas de pago.

## Parámetros

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `numero_manifiesto` | string | Sí | Número del manifiesto, solo dígitos (ej. 000000). Nunca vacío. |

## Endpoint

- **URL:** `https://n8n.oplcarga.com/webhook/4e0cdf59-6b88-496d-a632-3534acca44ad`
- **Headers:**
  - `Authorization`: `<secreto>`

## Uso en skills

- **Asignada a:** [sobre_anticipo](../skills/09-sobre_anticipo.md), [oferta_carga_nacional](../skills/20-oferta_carga_nacional.md), [documentos_viaje_solicitud](../skills/22-documentos_viaje_solicitud.md), [horarios_transito](../skills/30-horarios_transito.md), [directorio_agencias](../skills/33-directorio_agencias.md)

## Metadatos

| Campo | Valor |
|---|---|
| id | `0a117647-4e45-4117-a7e5-ee2b28fa614f` |
| agentId | `0daa08a5-24bd-46e7-8513-d8a0913e5438` |
| createdAt | 2026-10-28 16:27:25.623488+00 |
| updatedAt | 2026-10-28 19:31:15.659048+00 |
