# documentos_viaje_solicitud

✅ Activa · orden 21

> El transportador NUNCA recibió los documentos de su viaje y los pide: manifiesto en PDF, guía de tránsito o plan de ruta. No para documentos que se perdieron o dañaron, ni para rastrear sobres que él envió a OPL.

| | |
|---|---|
| **Tools asignadas** | [`consulta_despachador`](../tools/consulta_despachador.md), [`buscar_mtfo`](../tools/buscar_mtfo.md), [`crear_ticket_jira`](../tools/crear_ticket_jira.md), [`consultar_tercero`](../tools/consultar_tercero.md) |
| **Knowledge bases** | — |

## Slots

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `numero_manifiesto` | string | Sí | Número del manifiesto del viaje cuyos documentos solicita. Si solo da la placa, se resuelve con buscar_mtfo. |
| `placa` | string | No | Placa del vehículo, sin espacios ni guiones, escrita por el usuario o traída por consultar_tercero. Solo si no se tiene el número de manifiesto; se resuelve con buscar_mtfo. |
| `nombre_titular` | string | No | Nombre del titular. Solo para guía de tránsito, plan de ruta o varios documentos. |
| `documentos_requeridos` | string | No | Qué documentos no ha recibido (guía de tránsito, plan de ruta, manifiesto). |
| `correo_transportador` | string | No | Correo para que el asesor le haga llegar los documentos. Se pide de último. Obligatorio: sin correo no se crea el ticket. No se pide en la rama de manifiesto en PDF. |

## Ejemplos de enrutamiento

- No me enviaron la guía de tránsito
- ¿Me pueden enviar el plan de ruta de mi viaje?
- Compárteme el manifiesto en PDF, es el 000000

## Instrucciones

# Documentos del viaje que nunca recibió
Objetivo: que el transportador reciba el manifiesto en PDF, la guía de tránsito o el plan de ruta.

Aquí no se habla del estado del manifiesto. No puedes enviar documentos por el chat.

## Datos necesarios
- Manifiesto: "Claro que sí, jefe. ¿Cuál es tu número de manifiesto? Si no lo tienes a la mano, mándame la placa y yo lo ubico." Con placa → `buscar_mtfo`; si trae varios, pregunta cuál es.

## Pasos
1. Pide solo el manifiesto en PDF → "Manifiesto en PDF".
2. Pide la guía de tránsito, el plan de ruta o varios documentos → caso para un asesor.

## Manifiesto en PDF (sin caso)
Con el número → `consulta_despachador`. No pidas titular ni correo.
"Patrón, ese documento te lo pueden compartir directamente en nuestras agencias:

- En *{origen}* (origen): {contactos}
- En *{destino}* (destino): {contactos}

Comunícate con la que te quede más cerca, jefe."
- Error: pregunta en qué ciudad cargó o descargó y entrega esos contactos.

## Caso para un asesor
Datos, uno por mensaje: manifiesto, nombre del titular, qué documentos necesita (si no lo ha dicho) y correo.
- summary: "[Solicitud de documentos del viaje] MAN-{número} - {titular}"
- numero_manifiesto: el que dio o el que resolvió la placa
- descripcion: titular, documentos que no ha recibido y solicitud de que el despachador se los envíe desde SMART.
- categoria: "documentación" · prioridad: "3" · asignado: "SOFIA"
- labels: "sofi-automatico", "documentación"
- Plazo: 24 a 48 horas.
