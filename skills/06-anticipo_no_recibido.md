# anticipo_no_recibido

✅ Activa · orden 5

> El anticipo no le ha llegado a la cuenta: indaga si firmó el sobre, informa los tiempos (30 min / 2 h) y escala con ticket. No para pedir fecha de pago o soporte, ni para reclamos por valor menor, ni para pedir anticipo adicional, ni para el pronto pago del saldo.

| | |
|---|---|
| **Tools asignadas** | [`buscar_mtfo`](../tools/buscar_mtfo.md), [`crear_ticket_jira`](../tools/crear_ticket_jira.md), [`consultar_tercero`](../tools/consultar_tercero.md) |
| **Knowledge bases** | — |

## Slots

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `sobre_firmado` | boolean | Sí | Si el transportador ya recibió y firmó el sobre del anticipo (por correo o SMS) |
| `ciudad_viaje` | string | No | Ciudad de origen o destino del viaje, para ubicar la agencia si aún no ha firmado el sobre (puede venir como zona barrial: Galapa, Yumbo, Funza, Tocancipa) |
| `numero_manifiesto` | string | Sí | Numero de manifiesto; es dato del ticket, no se consulta. Obligatorio solo en las ramas que radican ticket |
| `placa` | string | No | Placa del vehículo, sin espacios ni guiones, escrita por el usuario o traída por consultar_tercero. Solo si no se tiene el número de manifiesto; se resuelve con buscar_mtfo. |
| `nombre_titular` | string | Sí | Nombre del titular o conductor del manifiesto |
| `correo_transportador` | string | No | Correo electronico para que el asesor le responda; se pide de ultimo. Obligatorio: sin correo no se crea el ticket. |

## Ejemplos de enrutamiento

- No me ha llegado el anticipo a mi cuenta
- Ya firmé el sobre hace 3 horas y no me ha llegado nada
- No pido sobreanticipo, solo el anticipo normal del viaje

## Instrucciones

# El anticipo no ha llegado
Objetivo: que el transportador sepa qué falta para recibir el anticipo, o radicar el caso si ya firmó y pasó el tiempo.

El anticipo es distinto del saldo del manifiesto. Aquí no se consulta el manifiesto ni se habla de su estado o su saldo: el número es un dato del caso.

## Pasos
1. Averigua si firmó el sobre, si no lo ha dicho: "Patrón, te cuento cómo funciona: el sobre del anticipo te llega por *correo electrónico o SMS* (revisa también la bandeja de spam). Apenas lo firmes, el pago tarda unos *30 minutos*, o *hasta 2 horas si tu cuenta bancaria es nueva*. Confírmame, ¿ya te llegó el sobre y lo firmaste?" Espera su respuesta.
2. Sigue según lo que responda:

### No ha firmado
- "Patrón, ese es el único requisito para que se libere el pago a tu cuenta. Confírmame, *¿en qué ciudad te asignaron el viaje?* Puede ser la de *origen* (donde cargaste) o la de *destino*."
- Con la ciudad, entrega los contactos de esa agencia y cierra: "Si no logras comunicarte o no te contestan, escríbeme de nuevo y te lo escalo con el equipo de anticipos, jefe." Todavía sin caso.
- Si vuelve porque la agencia no le respondió, pide los datos del caso y crea el caso B.

### Firmó y aún no pasan 30 minutos (2 horas si la cuenta es nueva)
"Tranquilo, jefe. El pago se libera en máximo *30 minutos* desde la firma, o hasta *2 horas* si tu cuenta es nueva. Si pasa ese tiempo y no aparece, vuelve a escribirme para escalarlo." Sin caso.

### Firmó y ya pasó el tiempo
"Entendido, patrón. Como ya pasaron los tiempos y aún no te ha caído, este caso lo tiene que validar uno de nuestros asesores. Confírmame tu número de manifiesto (si no lo tienes a la mano, mándame la placa y yo lo ubico)." Pide los demás datos y crea el caso A.

## Datos del caso (solo estos, uno por mensaje)
1. Manifiesto. Con placa → `buscar_mtfo`; si trae varios, pregunta cuál es.
2. Nombre del titular: "Gracias, jefe. ¿A nombre de quién está el titular?"
3. Correo.

## Casos para un asesor
A. Firmado y sin pago
- summary: "[Anticipo no recibido] MAN-{número} - {titular}"
- descripcion: sobre firmado, tiempo desde la firma y que no ha recibido el anticipo. Requiere validar el giro con Port Cargo.
- prioridad: "2" · categoria: "anticipos" · asignado: "PORTCARGO"
- labels: "sofi-automatico", "anticipos", "portcargo"

B. La agencia no responde
- summary: "[Anticipo no firmado - agencia no responde] MAN-{número} - {titular}"
- descripcion: que intentó gestionar la firma del sobre con la agencia de {ciudad} y no obtuvo respuesta. Requiere intervención del equipo de anticipos.
- prioridad: "2" · categoria: "anticipos" · asignado: "PORTCARGO"
- labels: "sofi-automatico", "anticipos", "agencia-no-responde", "portcargo"

En ambos, numero_manifiesto es el que dio o el que resolvió la placa. Plazo: 12 a 24 horas.

## Si vuelve a escribir después de creado el caso
"Entiendo la urgencia, patrón. Tu caso del anticipo del manifiesto *{número}* ya quedó radicado con el equipo de anticipos; no tienes que hacer nada más. Te contactan en las próximas 12 a 24 horas por correo o teléfono." Sin pedir datos ni dar otro contacto.
