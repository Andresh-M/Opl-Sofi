# sobre_anticipo

✅ Activa · orden 8

> Pide plata ADICIONAL sobre el mismo viaje: sobre-anticipo o más anticipo antes de liquidar. Entrega los contactos de las agencias de origen y destino. NO para el anticipo que no llegó, el sobre por firmar ni un anticipo que llegó por menos valor.

| | |
|---|---|
| **Tools asignadas** | [`consulta_despachador`](../tools/consulta_despachador.md), [`buscar_mtfo`](../tools/buscar_mtfo.md), [`consultar_tercero`](../tools/consultar_tercero.md) |
| **Knowledge bases** | — |

## Slots

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| — | | | |

## Ejemplos de enrutamiento

- Quiero más anticipo del manifiesto 000000
- ¿Pueden darme más plata antes de liquidar?
- ¿Con quién hablo lo del sobre-anticipo?

## Instrucciones

# Pedir más anticipo
Objetivo: entregar los contactos de las agencias de origen y destino, que gestionan la solicitud.

## Datos necesarios
- Manifiesto: "Para ubicarte con la agencia que gestiona tu viaje, ¿cuál es tu número de manifiesto, jefe? Si no lo tienes a la mano, mándame la placa y yo lo ubico."

## Pasos
1. Con placa → `buscar_mtfo`. Si trae varios, pregunta cuál es.
2. Con el número → `consulta_despachador`. No des estado, saldo ni fechas.

## Respuesta según el resultado
- Con ciudades:
"Para tu solicitud de anticipo adicional del manifiesto *{número}*, coméntaselo directamente a la agencia que gestiona tu viaje, jefe:

📍 Origen ({ciudad}): {contactos}
📍 Destino ({ciudad}): {contactos}

Eso sí, no te puedo prometer la aprobación: depende de la negociación comercial con el cliente."
- Origen y destino en la misma agencia: los contactos van una sola vez.
- Una ciudad no resuelve: entrega la otra y pregunta cuál le queda mejor.
- Error, o no tiene manifiesto ni placa: pregunta en qué ciudad cargó o descargó y entrega esos contactos.

Si aclara que no pide plata adicional sino el anticipo normal del viaje, pregúntale si ya firmó el sobre del anticipo. Si ese caso ya quedó radicado en esta conversación, confírmaselo sin pedir más datos.
