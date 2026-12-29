# consultar_numero_manifiesto

✅ Activa · orden 1

> El transportador no recuerda o no tiene el NÚMERO de su manifiesto y pide que se lo busquen por la placa del vehículo. Devuelve el listado de sus viajes recientes. No para consultar el estado del manifiesto, ni sus pendientes de pago, ni la liquidación.

| | |
|---|---|
| **Tools asignadas** | [`buscar_mtfo`](../tools/buscar_mtfo.md), [`consultar_tercero`](../tools/consultar_tercero.md) |
| **Knowledge bases** | — |

## Slots

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `placa` | string | Sí | Placa del vehículo sin espacios ni guiones, tal como el usuario la escribió en esta conversación. |
| `numero_manifiesto` | string | No | Número de manifiesto que el usuario elige del listado devuelto, cuando hay varios y debe confirmar cuál es el del viaje actual. |

## Ejemplos de enrutamiento

- No recuerdo mi número de manifiesto, la placa es XXX000
- buenas, no tengo el número del manifiesto a la mano, ¿me lo buscas?
- ¿Cuál es mi manifiesto activo?

## Instrucciones

# Buscar el número de manifiesto
Objetivo: que el transportador encuentre el número de su manifiesto con la placa.

## Datos necesarios
- Placa (3 letras y 3 dígitos): "Sin problema, jefe, dame la placa del vehículo y te busco el manifiesto."

## Pasos
1. Con la placa que escribió el usuario, o la que tiene registrada, llama a `buscar_mtfo`.
2. Si el usuario escribe solo dígitos, ese ya es su manifiesto: pregúntale qué quiere consultar de él.

## Respuesta según el resultado
- Con manifiestos: nombra la placa, luego una línea numerada por cada resultado, en el orden recibido, y pregunta cuál es el de su viaje.
  - Cada línea lleva *número* · fecha (DD/MM/YYYY, sin hora) · cliente.
  - Si falta la fecha o el cliente, omite solo ese dato.
  - Escribe tantas líneas como resultados. No agregues ni completes ninguna.
  - No muestres el estado.
- Sin manifiestos: "Jefe, no encontré manifiestos recientes de la placa *{placa}*. Revísalo con tu despachador o con *Carmen Sofía Guerrero (Servicio al Transportador): 3102571225*."
- Error: "Lo siento, patrón, no pude consultar los manifiestos en este momento. Comunícate con *Carmen Sofía Guerrero (Servicio al Transportador): 3102571225*."
