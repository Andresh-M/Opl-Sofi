# `consulta_felectronica`

✅ Activa · `POST` · timeout 20000 ms

## Descripción

Retorna el estado de aceptación de una factura electrónica. Se requiere el número de documento, el nombre del remitente y su número de identificación.
 SIEMPRE que tengas los 3 datos requeridos, debes llamar esta función antes de afirmar si la factura fue aceptada, rechazada o está pendiente.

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
- **Mencionada en instrucciones de:** [facturacion_electronica_envio](../skills/15-facturacion_electronica_envio.md), [estado_factura_electronica](../skills/16-estado_factura_electronica.md)

## Metadatos

| Campo | Valor |
|---|---|
| id | `293d0b4e-37fd-4ea7-97c2-f9c70c38f54e` |
| agentId | `0daa08a5-24bd-46e7-8513-d8a0913e5438` |
| createdAt | 2026-06-02 15:36:27+00 |
| updatedAt | 2026-09-29 14:20:59.658426+00 |
