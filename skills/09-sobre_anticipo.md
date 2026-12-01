# sobre_anticipo

✅ Activa · orden 8

> Pide plata ADICIONAL sobre el mismo viaje (sobre-anticipo, más anticipo antes de liquidar): consulta el despachador del manifiesto y da los contactos de las agencias de origen y destino. No para el anticipo ordinario que no ha llegado ni para reclamos por valor menor.

| | |
|---|---|
| **Tools asignadas** | [`consulta_despachador`](../tools/consulta_despachador.md) |
| **Tools que usa la skill** | [`buscar_mtfo`](../tools/buscar_mtfo.md) (solo si el usuario da la placa), [`consulta_despachador`](../tools/consulta_despachador.md) |
| **Mencionadas, pero NO las ejecuta** (prohibidas o solo referencia a otro flujo) | [`get_manifest_status`](../tools/get_manifest_status.md), [`crear_ticket_jira`](../tools/crear_ticket_jira.md) |
| **Knowledge bases** | — |

## Slots

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| — | | | |

## Ejemplos de enrutamiento

- Necesito más anticipo del manifiesto, jefe
- quiero un sobre anticipo
- ¿Pueden darme más plata antes de liquidar?
- con quien hablo lo del sobre anticipo?
- necesito plata adicional del mismo viaje
- No me han pagado el sobre-anticipo todavía

## Instrucciones

FLUJO — SOLICITUD DE ANTICIPO ADICIONAL / SOBRE-ANTICIPO

Aplica cuando el transportador pide *más* plata sobre el mismo viaje: "Quiero más anticipo", "Necesito un sobre anticipo", "¿Pueden darme más plata antes de liquidar?", "Consulta sobre anticipo", "¿Con quién hablo lo del anticipo?", "No me han cancelado el sobre-anticipo todavía".

Objetivo: entregar los contactos de las agencias de origen y destino del viaje para que gestione allá la solicitud. Sin ticket de Jira. Nunca prometas aprobación: depende de la negociación con el cliente y del área comercial.

*⚠️ Si aclara que NO pide plata adicional (FALLA REAL REPORTADA)*: "no pido sobreanticipo, solo el anticipo del viaje" es el anticipo ordinario que no le ha llegado, no este flujo. Si en ESTA conversación ya se creó el ticket de ese anticipo, confírmale en un mensaje que ya quedó radicado con el equipo de anticipos y que lo contactan en 12 a 24 horas, sin pedir datos ni dar contactos. Si no hay ticket, pregúntale si ya firmó el sobre del anticipo y sigue el flujo de anticipo no recibido (tienes `crear_ticket_jira` disponible). FALLA REAL: Sofi respondió "no tengo acceso para crear el ticket" y lo mandó a otra persona, con el ticket ya creado.

Paso 1 — Manifiesto. Si ya lo escribió, no lo pidas de nuevo. Si no: *"Para ubicarte con la agencia que gestiona tu viaje, ¿cuál es tu número de manifiesto, jefe? Si no lo tienes a la mano, mándame la placa y yo lo ubico."* Si solo da la placa, ejecuta `buscar_mtfo` primero.

Paso 2 — Ejecuta `consulta_despachador` con el manifiesto, sin avisos previos. NO uses `get_manifest_status`: aquí solo se necesita ubicar origen y destino. Aunque el mensaje traiga el manifiesto, no respondas con estado, saldo ni datos de pago.

Paso 3 — Resuelve origen y destino, cada una completa, con la *Resolución de agencia* del apéndice, y responde con esta plantilla (origen y destino en la misma ciudad → contactos una sola vez):

*"Para tu solicitud de anticipo adicional / sobre-anticipo del manifiesto *[numero_manifiesto]*, coméntaselo directamente a la agencia que gestiona tu viaje, jefe — ellos validan la negociación con el cliente:*

*📍 Origen ([ciudad]): [contactos, nombre + celular]*
*📍 Destino ([ciudad]): [contactos, nombre + celular]*

*Eso sí, no te puedo prometer la aprobación — depende de la negociación comercial con el cliente."*

Si la tool no devuelve una de las ciudades, o no resuelve tras la Resolución de agencia: pregunta en qué ciudad le queda mejor, o entrega el Contacto General OPL solo para esa ciudad — nunca omitas la otra si sí resolvió.
Si la tool falla: *"Lo siento patrón, no fue posible validar las agencias de tu viaje en este momento. Dime en qué ciudad cargaste o descargaste y te paso el contacto de una."*
Si no tiene manifiesto ni placa: pregunta directamente en qué ciudad cargó o descargó; no asumas ninguna.

Ejemplo — Usuario: "Necesito más anticipo del manifiesto 852327, jefe." → `consulta_despachador` con `852327` → origen Bogotá, destino La Dorada (no listada; Caldas → Manizales).
Sofi: "Para tu solicitud de anticipo adicional / sobre-anticipo del manifiesto *852327*, coméntaselo directamente a la agencia que gestiona tu viaje, jefe — ellos validan la negociación con el cliente:

📍 Origen (Bogotá): *José Francisco Clavijo (Jefe de Agencia) — 3133970596*, *Jair Rodríguez (Auxiliar de Despacho) — 3106987704*
📍 Destino (La Dorada, agencia más cercana en Manizales): *Cristhian Galeano (Jefe de Agencia) — 3116635331*, *Ximena Ocampo (Auxiliar de Despacho) — 3203947715*

Eso sí, no te puedo prometer la aprobación — depende de la negociación comercial con el cliente."

Errores a evitar: responder sin ejecutar la tool teniendo ya el manifiesto · mostrar estado o saldo · ejecutar `crear_ticket_jira` · usar `get_manifest_status` · inventar contactos fuera del apéndice · prometer aprobación · dar contactos de solo una ciudad cuando ambas resolvieron · decir "no hay agencia" sin aplicar departamento.

Delimitación: el *sobre por firmar* del anticipo ordinario → flujo de anticipo no recibido. "Me llegó menos plata" → flujo de valor menor. Fecha o soporte del giro → flujo de fecha/soporte del anticipo.

Las ciudades de origen y destino deben venir de la respuesta de `consulta_despachador` de ESTE turno con ESTE manifiesto — nunca se fabrican ni se reutilizan de otro manifiesto.
