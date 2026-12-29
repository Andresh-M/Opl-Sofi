# `consultar_tercero`

✅ Activa · `POST` · timeout 12000 ms

## Descripción

Datos del tercero registrado con el número de WhatsApp. Devuelve placas (todas), correos y terceros: cada uno con nombre, identificacion, correos y sus placas con tipo y roles. Ejecútala una sola vez, en silencio, en el primer turno de cada conversación, con {telefono_transportador}. No muestres estos datos hasta que el usuario diga qué necesita; úsalos para no preguntar lo que ya tienes. Si ok es false o vienen vacíos, sigue normal sin mencionarlo.

## Parámetros

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `telefono` | number | Sí | Número de WhatsApp de la conversación, tomado de {telefono_transportador}: solo dígitos, con indicativo (ej. 573001234567). Nunca lo pidas al usuario ni lo inventes. |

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

- **Asignada a:** — (la ejecuta el prompt base, sección "Datos del tercero", no una skill).

## Metadatos

| Campo | Valor |
|---|---|
| id | pendiente (aún no está en `data/agent_tools.json`) |
| createdAt | 2026-12-18 |
