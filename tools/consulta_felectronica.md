# `consulta_felectronica`

✅ Activa · `POST` · timeout 20000 ms

## Descripción

Devuelve si una factura electrónica fue aceptada, rechazada o está pendiente. Necesita tres datos dados por el usuario: número de factura, nombre del remitente e identificación del remitente.

## Parámetros

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `remitente` | string | Sí | Nombre completo de persona o empresa pertenente a la factura |
| `n_documento` | string | Sí | Número único del documento |
| `n_identificacion` | string | Sí | numero de documento o nit del remitente |

## Endpoint

- **URL:** `https://n8n.oplcarga.com/webhook/802865d2-1648-4b08-beeb-f205e687d524`
- **Headers:**
  - `Authorization`: `<secreto>`

## Uso en skills

- **Asignada a:** [estado_factura_electronica](../skills/16-estado_factura_electronica.md)

## Metadatos

| Campo | Valor |
|---|---|
| id | `293d0b4e-37fd-4ea7-97c2-f9c70c38f54e` |
| agentId | `0daa08a5-24bd-46e7-8513-d8a0913e5438` |
| createdAt | 2026-06-02 15:36:27+00 |
| updatedAt | 2026-09-29 14:20:59.658426+00 |
