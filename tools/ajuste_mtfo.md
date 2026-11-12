# `ajuste_mtfo`

✅ Activa · `POST` · timeout 30000 ms

## Descripción

Retorna el motivo de ajuste y la cuenta por pagar (CxP) aplicada a un manifiesto dado su número.
 SIEMPRE que el usuario pregunte por un ajuste (existente, pendiente o su motivo), debes llamar esta función antes de responder — nunca asumas que el ajuste no existe o ya fue recibido sin haberla llamado.

## Parámetros

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `n_manifiesto` | string | Sí | Número único del manifiesto o guía de transporte afectada. Ej: '734420' |

## Endpoint

- **URL:** `https://n8n.oplcarga.com/webhook/8dcf4a28-0c0e-44af-adca-21a13322e46d`
- **Headers:**
  - `Authorization`: `<secreto>`

## Uso en skills

- **Asignada a:** —
- **Mencionada en instrucciones de:** [consultar_numero_manifiesto](../skills/02-consultar_numero_manifiesto.md), [anticipo_descuento_valor_menor](../skills/08-anticipo_descuento_valor_menor.md), [ajustes_pendientes](../skills/26-ajustes_pendientes.md)

## Metadatos

| Campo | Valor |
|---|---|
| id | `171bb58f-1d2c-4ce7-aea6-5f5c544fe7e9` |
| agentId | `0daa08a5-24bd-46e7-8513-d8a0913e5438` |
| createdAt | 2026-06-02 15:37:16+00 |
| updatedAt | 2026-09-29 14:20:59.658426+00 |
