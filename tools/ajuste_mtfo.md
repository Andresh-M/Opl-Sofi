# `ajuste_mtfo`

✅ Activa · `POST` · timeout 30000 ms

## Descripción

Devuelve los ajustes de un manifiesto: motivo y cuenta por pagar. Necesita el número de manifiesto. Úsala cuando el usuario pregunta por un ajuste.

## Parámetros

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `n_manifiesto` | string | Sí | Número del manifiesto, solo dígitos (ej. 000000). |

## Endpoint

- **URL:** `https://n8n.oplcarga.com/webhook/8dcf4a28-0c0e-44af-adca-21a13322e46d`
- **Headers:**
  - `Authorization`: `<secreto>`

## Uso en skills

- **Asignada a:** [ajustes_pendientes](../skills/26-ajustes_pendientes.md)

## Metadatos

| Campo | Valor |
|---|---|
| id | `171bb58f-1d2c-4ce7-aea6-5f5c544fe7e9` |
| agentId | `0daa08a5-24bd-46e7-8513-d8a0913e5438` |
| createdAt | 2026-06-02 15:37:16+00 |
| updatedAt | 2026-09-29 14:20:59.658426+00 |
