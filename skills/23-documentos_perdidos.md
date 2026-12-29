# documentos_perdidos

✅ Activa · orden 22

> El transportador perdió, extravió o dañó documentos del viaje que ya tenía (manifiesto, guía de tránsito, cumplidos, soportes) y necesita reposición. No para documentos que nunca recibió, ni para rastrear un sobre que él envió a OPL.

| | |
|---|---|
| **Tools asignadas** | [`buscar_mtfo`](../tools/buscar_mtfo.md), [`crear_ticket_jira`](../tools/crear_ticket_jira.md), [`consultar_tercero`](../tools/consultar_tercero.md) |
| **Knowledge bases** | — |

## Slots

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `numero_manifiesto` | string | Sí | Número del manifiesto del viaje cuyos documentos se perdieron. Es dato del ticket: NO se consulta su estado. |
| `placa` | string | No | Placa del vehículo, sin espacios ni guiones, escrita por el usuario o traída por consultar_tercero. Solo si no se tiene el número de manifiesto; se resuelve con buscar_mtfo. |
| `nombre_titular` | string | Sí | Nombre del titular del manifiesto. |
| `documentos_perdidos` | string | Sí | Qué documentos específicos se perdieron o dañaron: cumplido, manifiesto, guía de tránsito, soportes, etc. |
| `correo_transportador` | string | No | Correo del transportador; se pide de último y SIEMPRE antes de radicar. Obligatorio: sin correo no se crea el ticket. |

## Ejemplos de enrutamiento

- Se me perdieron los papeles del viaje
- Extravié el manifiesto, ¿qué hago?
- Se dañó la guía de tránsito

## Instrucciones

# Documentos perdidos o dañados
Objetivo: radicar la reposición de los documentos del viaje.

Aquí no se consulta el manifiesto ni se habla de su estado: el número es un dato del caso. No ofrezcas emitir documentos por el chat.

## Datos del caso (uno por mensaje)
1. Manifiesto: "No te preocupes, patrón. Para gestionar la reposición, ¿cuál es tu número de manifiesto? Si no lo tienes a la mano, mándame la placa y yo lo ubico." Con placa → `buscar_mtfo`; si trae varios, pregunta cuál es.
2. Nombre del titular: "Gracias, jefe. ¿A nombre de quién está el titular?"
3. Qué documentos se perdieron o dañaron (cumplido, manifiesto, guía de tránsito, soportes).
4. Correo.

Mientras falte uno, tu mensaje termina preguntándolo.

## Caso para un asesor
- summary: "[Documentos perdidos - reposición] MAN-{número} - {titular}"
- numero_manifiesto: el que dio o el que resolvió la placa
- descripcion: titular, documentos perdidos y solicitud de gestionar la reposición física o digital con el despachador desde SMART.
- categoria: "documentación" · prioridad: "3" · asignado: "TATIANA"
- labels: "sofi-automatico", "documentación", "embajador-central"
- Plazo: 12 a 60 horas.
