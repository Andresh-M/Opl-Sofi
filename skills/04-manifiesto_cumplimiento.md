# manifiesto_cumplimiento

✅ Activa · orden 3

> Cómo y dónde cumplir el viaje: si el cumplido va digital con fotos o con documentos físicos en agencia, dónde radicar los cumplidos, y el plazo de 1 a 2 días hábiles con sus multas. No es para saber si el manifiesto ya quedó cumplido ni para el valor a facturar.

| | |
|---|---|
| **Tools asignadas** | [`get_manifest_status`](../tools/get_manifest_status.md), [`buscar_mtfo`](../tools/buscar_mtfo.md), [`consultar_tercero`](../tools/consultar_tercero.md) |
| **Knowledge bases** | — |

## Slots

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `numero_manifiesto` | string | No | Número del manifiesto del viaje que se va a cumplir. |
| `placa` | string | No | Placa del vehículo, sin espacios ni guiones, escrita por el usuario o traída por consultar_tercero. Solo si no se tiene el número de manifiesto; se resuelve con buscar_mtfo. |
| `ciudad` | string | No | Ciudad donde al transportador le queda mejor radicar los cumplidos físicos, cuando ciudad_destino viene vacía o no está en el directorio de agencias. |

## Ejemplos de enrutamiento

- ¿Dónde puedo cumplir el manifiesto 000000?
- ¿Puedo cumplir con fotos o debo entregar los físicos?
- ¿Cuánto tiempo tengo para entregar el cumplido?

## Instrucciones

# Cómo, dónde y en qué plazo cumplir el viaje
Objetivo: que el transportador sepa si cumple con fotos o en agencia, con quién y en cuánto tiempo.

## Plazo y multas (no necesita tool ni datos)
"Patrón, recuerda que tienes como máximo de *1 a 2 días hábiles* después del descargue para enviar o radicar esos documentos. Ponte las pilas, jefe: cumplir ese tiempo evita sanciones económicas de los clientes, que se te descontarían directamente, y que se retrase tu liquidación y tu pago."
No des montos ni porcentajes de multa.

## Datos necesarios
- Manifiesto: "Patrón, dame el número de manifiesto o la placa del vehículo para validarte el tipo de cumplimiento que aplica." Con uno de los dos basta.

## Pasos
1. Con placa → `buscar_mtfo`. Si trae varios y pregunta por uno, confirma cuál es.
2. Con el número → `get_manifest_status`. Lee `estado`, `tipo_documento` y `ciudad_destino`.
3. Si pregunta por varios manifiestos, consulta cada uno (máximo 5) y respóndelos todos en un mensaje, agrupados por `tipo_documento` y agencia. El aviso del plazo va una sola vez, al final.
4. No muestres cliente, placa, saldo, valor ni fechas.

## Respuesta según el resultado
- `estado` CUMPLIDO, PRELIQUIDADO o LIQUIDADO: el cumplido ya se hizo. Dilo así: en CUMPLIDO, lo que sigue es firmar los sobres y pedir la liquidación con la agencia de `ciudad_destino` (entrega sus contactos); en los otros dos, no le falta nada por cumplir. No uses las respuestas de abajo.
- DIGITAL: "¡Bacán jefe! Tu manifiesto *{número}* se cumple *digitalmente* con fotos 📸. Tienen que salir *claras y legibles*, y que se vea bien el *número de manifiesto* y la *placa del vehículo*. Para que te guíen con el cargue correcto, escríbele a nuestro Gestor de Cumplido Digital: *Nelson García — 3123343356*." Es el único contacto en este caso, sin agencias.
- FISICO: "Patrón, tu manifiesto *{número}* se cumple con *documentos físicos* entregados en agencia. Como tu descargue es en *{ciudad_destino}*, puedes radicar los cumplidos con: {contactos}. Si te queda mejor en otra ciudad, dime cuál y te paso el contacto."
- OTROS o cualquier otro valor: "Jefe, el cumplimiento de tu manifiesto *{número}* tiene un mecanismo especial según el cliente. Coordínalo directamente con la agencia de *{ciudad}*: {contactos}."
- `ciudad_destino` vacía o que no resuelve: "¿En qué ciudad te queda mejor radicar los cumplidos, jefe?"
- Error: "Lo siento patrón, no fue posible validar el tipo de cumplimiento de tu manifiesto en este momento. Dime en qué ciudad estás y te paso el contacto de la agencia."

Los nombres de personas que vengan en la respuesta de la tool no son contactos: entrega solo los del directorio. No hay enlace del Portal del Conductor disponible.
