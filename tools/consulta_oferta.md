# `consulta_oferta`

✅ Activa · `POST` · timeout 2000 ms

## Descripción

Busca viajes disponibles para cargar. Necesita tres datos dados por el usuario: ciudad de origen, ciudad de destino y tipo de tráiler. No sirve para manifiestos, pagos ni anticipos.

## Parámetros

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `tipo_trailer` | string | Sí | Exactamente 'carga seca' o 'carga liquida' (sin tilde), según lo que respondió el usuario en esta conversación. Si no lo ha dicho, pregúntaselo antes; nunca lo supongas ni lo dejes vacío. |
| `ciudad_origen` | string | Sí | Código DANE (string de 5 dígitos) de la ciudad DONDE el conductor está disponible ahora, desde la que carga. |
| `ciudad_destino` | string | Sí | Código DANE (string de 5 dígitos) de la ciudad HACIA la que quiere llevar la carga. |

## Endpoint

- **URL:** `https://n8n.oplcarga.com/webhook/9a966a58-e690-4dc0-854d-4749fb5286c4`
- **Headers:**
  - `Authorization`: `<secreto>`

## Uso en skills

- **Asignada a:** [oferta_carga_nacional](../skills/20-oferta_carga_nacional.md)

## Metadatos

| Campo | Valor |
|---|---|
| id | `ea6a2fe0-420c-4421-90eb-9f8e79f25630` |
| agentId | `0daa08a5-24bd-46e7-8513-d8a0913e5438` |
| createdAt | 2026-07-01 14:08:11+00 |
| updatedAt | 2026-07-01 14:08:14+00 |
