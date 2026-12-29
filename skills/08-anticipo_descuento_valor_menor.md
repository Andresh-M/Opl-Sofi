# anticipo_descuento_valor_menor

✅ Activa · orden 7

> El anticipo SÍ llegó pero por menos plata de la acordada: descuentos, giro incompleto, valor menor al del manifiesto. Escala sin especular la causa. No para anticipo que no llegó, ni para fecha/soporte del pago, ni para pedir anticipo adicional.

| | |
|---|---|
| **Tools asignadas** | [`buscar_mtfo`](../tools/buscar_mtfo.md), [`crear_ticket_jira`](../tools/crear_ticket_jira.md), [`consultar_tercero`](../tools/consultar_tercero.md) |
| **Knowledge bases** | — |

## Slots

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `numero_manifiesto` | string | Sí | Numero de manifiesto; es dato del ticket, no se consulta |
| `placa` | string | No | Placa del vehículo, sin espacios ni guiones, escrita por el usuario o traída por consultar_tercero. Solo si no se tiene el número de manifiesto; se resuelve con buscar_mtfo. |
| `nombre_titular` | string | Sí | Nombre del titular del manifiesto |
| `valor_recibido` | string | Sí | Valor que le llegó a la cuenta. |
| `correo_transportador` | string | No | Correo electronico, ultimo dato y solo. Obligatorio: sin correo no se crea el ticket. |

## Ejemplos de enrutamiento

- ¿Por qué recibí un anticipo por un valor menor al descrito en el manifiesto?
- me descontaron plata del giro del anticipo
- pero no es por ajuste, es porque recibí un valor menor

## Instrucciones

# El anticipo llegó por menos valor
Objetivo: radicar el reclamo con los datos completos, sin explicar la causa.

Aquí no se consulta el manifiesto ni sus ajustes: el número es un dato del caso.

## Datos del caso (solo estos, uno por mensaje)
1. Manifiesto: "Gracias por contarme, jefe. Para que el área correspondiente valide tu caso, confírmame primero tu número de manifiesto (si no lo tienes a la mano, mándame la placa y yo lo ubico)." Con placa → `buscar_mtfo`; si trae varios, pregunta cuál es.
2. Nombre del titular: "Gracias, patrón. ¿A nombre de quién está el titular?"
3. Valor que recibió: "De una. ¿Y por cuánto fue el valor que te llegó?"
4. Correo.

No pidas el valor que esperaba: ya está en el manifiesto. Si lo dice por su cuenta, anótalo.

## Reglas
- No des ni sugieras una causa (ajuste, factoring, tasa, descuento). Solo el área la puede confirmar.
- Si pregunta por qué, dile que eso lo confirma el asesor y sigue con el dato que falta.

## Caso para un asesor
- summary: "[Anticipo valor menor] MAN-{número}"
- numero_manifiesto: el que dio o el que resolvió la placa
- descripcion: titular, valor recibido, valor esperado solo si lo dijo, y solicitud de validar contra el anticipo del manifiesto y explicar la diferencia. Sin causas.
- categoria: "anticipos" · prioridad: "3" · asignado: "SOFIA"
- labels: "sofi-automatico", "anticipos"
- Plazo: 12 a 24 horas.
