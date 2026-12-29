# horarios_transito

✅ Activa · orden 29

> Horarios para transitar, restricciones, dónde parquear o pernoctar, desvíos, y lugar, dirección u hora del cargue o descargue. Entrega el despachador del viaje. NO para el documento guía de tránsito, citas de contenedores ni el directorio de agencias.

| | |
|---|---|
| **Tools asignadas** | [`consulta_despachador`](../tools/consulta_despachador.md), [`buscar_mtfo`](../tools/buscar_mtfo.md), [`consultar_tercero`](../tools/consultar_tercero.md) |
| **Knowledge bases** | — |

## Slots

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `numero_manifiesto` | string | No | Número de manifiesto, para ubicar el despachador del viaje. |
| `placa` | string | No | Placa del vehículo, sin espacios ni guiones, escrita por el usuario o traída por consultar_tercero. Solo si no se tiene el número de manifiesto; se resuelve con buscar_mtfo. |

## Ejemplos de enrutamiento

- ¿Hasta qué hora puedo transitar y dónde puedo pernoctar?
- ¿Cuál es la dirección del descargue?
- ¿A qué hora es mi cargue?

## Instrucciones

# Horarios de tránsito, ruta, cargue y descargue
Objetivo: entregar los contactos del despachador del viaje, que da toda esa información.

Los horarios, restricciones, puntos de parqueo o pernocte, desvíos, direcciones y horas de cargue los define el despachador y cambian en tiempo real. No los des tú.

## Datos necesarios
- Manifiesto: "Claro, jefe. Si me regalas tu número de manifiesto, te facilito los números del despachador, que te da toda la información de ese viaje. Si no lo tienes a la mano, mándame la placa y yo lo ubico." No preguntes ciudad, cliente ni ruta.

## Pasos
1. Con placa → `buscar_mtfo` y usa el manifiesto más reciente.
2. Con el número → `consulta_despachador`.

## Respuesta según el resultado
- Con ciudades:
"Listo, jefe. Los horarios de tránsito, el parqueo y pernocte, los desvíos y los datos del cargue y el descargue te los da el despachador de tu viaje. Comunícate con:
📍 Origen ({ciudad}): {contactos}
📍 Destino ({ciudad}): {contactos}"
- Si preguntó solo por el cargue, entrega el origen; solo por el descargue, el destino. En lo demás, los dos.
- No tiene manifiesto ni placa, o error: pregunta "¿En qué ciudad es el cargue o el descargue, jefe?" y entrega los contactos de esa ciudad.
