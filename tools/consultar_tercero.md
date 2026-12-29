# `consultar_tercero`

✅ Activa · `POST` · timeout 12000 ms

## Descripción

Datos del tercero registrado con el número de WhatsApp: placas, correos y terceros, cada uno con nombre, identificación, correos y placas. Úsala una sola vez por conversación, en silencio, en el primer turno, con el teléfono de "User reference". No muestres estos datos hasta que el usuario diga qué necesita. Si ok es false o vienen vacíos, sigue normal sin mencionarlo.

## Parámetros

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `telefono` | number | Sí | Número de WhatsApp de la conversación, tomado de "User reference" cuando "Reference type" es phone: solo dígitos, con indicativo (ej. 573001234567). Nunca lo pidas al usuario ni lo inventes. |

## Endpoint

- **URL:** `https://n8n.oplcarga.com/webhook/telefono`

## Respuesta

Ejemplo con datos ficticios:

```json
{
    "ok": true,
    "telefono": "3001234567",
    "total_terceros": 1,
    "placas": ["XXX000", "XXX111"],
    "correos": [],
    "terceros": [
        {
            "identificacion": "0000000",
            "nombre": "NOMBRE DEL TERCERO",
            "correos": [],
            "placas": [
                { "placa": "XXX000", "tipo": "VEHICULO", "roles": ["CONDUCTOR"] },
                { "placa": "XXX111", "tipo": "VEHICULO", "roles": ["CONDUCTOR"] }
            ]
        }
    ]
}
```

| Campo | Uso en Sofi |
|---|---|
| `telefono` | El webhook encuentra el número con o sin el indicativo 57 (confirmado el 2026-12-18). |
| `ok` | `false` → sigue el flujo normal, sin mencionarlo. |
| `placas` | Lista de todas las placas del número. Con una sola, `buscar_mtfo` directo; con varias, le pregunta con cuál consultar. |
| `correos` | Puede venir vacío: en ese caso el correo se pide como siempre. |
| `total_terceros` / `terceros` | Con más de un tercero no se ofrecen nombre ni identificación, porque no se sabe quién escribe. |
| `terceros[].placas[].tipo` / `roles` | Pendiente de definir: qué tipos existen además de `VEHICULO` y qué roles además de `CONDUCTOR`. |

## Uso

- **Asignada a:** [estado_manifiesto](../skills/01-estado_manifiesto.md), [consultar_numero_manifiesto](../skills/02-consultar_numero_manifiesto.md), [liquidacion_manifiesto](../skills/03-liquidacion_manifiesto.md), [manifiesto_cumplimiento](../skills/04-manifiesto_cumplimiento.md), [valor_facturar_manifiesto](../skills/05-valor_facturar_manifiesto.md), [anticipo_no_recibido](../skills/06-anticipo_no_recibido.md), [anticipo_fecha_soporte_ach](../skills/07-anticipo_fecha_soporte_ach.md), [anticipo_descuento_valor_menor](../skills/08-anticipo_descuento_valor_menor.md), [sobre_anticipo](../skills/09-sobre_anticipo.md), [cronograma_pagos](../skills/10-cronograma_pagos.md), [pendientes_pago](../skills/12-pendientes_pago.md), [pagos_descuentos_prestamos](../skills/13-pagos_descuentos_prestamos.md), [facturacion_electronica_envio](../skills/15-facturacion_electronica_envio.md), [estado_factura_electronica](../skills/16-estado_factura_electronica.md), [oferta_carga_nacional](../skills/20-oferta_carga_nacional.md), [documentos_viaje_solicitud](../skills/22-documentos_viaje_solicitud.md), [documentos_perdidos](../skills/23-documentos_perdidos.md), [guias_devueltas_recepcion](../skills/24-guias_devueltas_recepcion.md), [ajustes_pendientes](../skills/26-ajustes_pendientes.md), [horarios_transito](../skills/30-horarios_transito.md), [directorio_agencias](../skills/33-directorio_agencias.md), [pronto_pago_no_cancelado](../skills/34-pronto_pago_no_cancelado.md), [pagos_varios_manifiestos](../skills/35-pagos_varios_manifiestos.md), [escalamiento_general](../skills/37-escalamiento_general.md)
- La regla de uso está en el prompt base, sección "Datos registrados del usuario".

## Metadatos

| Campo | Valor |
|---|---|
| id | pendiente (aún no está en `data/agent_tools.json`) |
| createdAt | 2026-12-18 |
