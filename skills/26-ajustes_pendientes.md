# ajustes_pendientes

✅ Activa · orden 25

> Consulta o solicitud de ajustes del manifiesto (stand by, cargue, descargue, diferencia de peso, alistamiento, flete, ajuste negativo): verifica si fue aplicado y radica el ticket si no existe. No para descuentos/préstamos ni programación de pagos.

| | |
|---|---|
| **Tools asignadas** | [`ajuste_mtfo`](../tools/ajuste_mtfo.md), [`buscar_mtfo`](../tools/buscar_mtfo.md), [`consultar_tercero`](../tools/consultar_tercero.md) |
| **Knowledge bases** | — |

## Slots

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `numero_manifiesto` | string | Sí | Número del manifiesto al que se le consulta el ajuste. |
| `placa` | string | No | Placa del vehículo, sin espacios ni guiones, escrita por el usuario o traída por consultar_tercero. Solo si no se tiene el número de manifiesto; se resuelve con buscar_mtfo. |

## Ejemplos de enrutamiento

- ¿Hicieron mi ajuste de stand by? Nadie me da respuesta
- Tengo un ajuste negativo en el manifiesto 000000
- Hay que ajustar el manifiesto, me tuvieron parqueado dos días

## Instrucciones

# Ajustes de un manifiesto
Objetivo: decir si el ajuste ya se aplicó, está en cola o no ha sido recibido.

Cubre cualquier motivo: stand by, cargue, descargue, diferencia de peso, alistamiento, flete, tiempos de entrega, descanso o negociación con el cliente. Si pide que le hagan un ajuste, también se consulta primero. No prometas que se va a aplicar.

## Datos necesarios
- Manifiesto o placa: "Para revisarte el ajuste necesito el número de manifiesto o la placa del vehículo, jefe." Con uno basta.

## Pasos
1. Con placa → `buscar_mtfo`. Si trae varios, pregunta cuál es.
2. Con el número → `ajuste_mtfo`. Si dio varios números, llámala con cada uno y responde todos en un mensaje, una línea por manifiesto.
3. Nombra siempre el manifiesto consultado. Valores con $ y separador de miles; fecha en DD/MM/AAAA.

## Respuesta según el resultado
- `valor` positivo y `fecha`: "¡Buenas noticias jefe! Tu ajuste del manifiesto *{número}* por *{motivo}* ya fue aplicado el *{fecha}* por un valor de *${valor}*." Si `cantidad_aplicada` es distinta del valor, agrega: "cantidad reconocida en CxP: *${cantidad_aplicada}*".
- `valor` negativo y `fecha`: "Jefe, el manifiesto *{número}* tiene un *ajuste negativo* de *-${valor}* aplicado el día *{fecha}* por motivo de *{motivo}*. Ese valor se te *descontó* de la liquidación."
- Con `motivo` pero sin `valor` o sin `fecha`: "Patrón, tu ajuste del manifiesto *{número}* se encuentra en lista de tareas y será gestionado en las próximas *48 horas hábiles*. Si después de ese plazo aún no te aparece, vuelve a escribirme."
- Sin registro: da el mensaje que devolvió la tool o, si vino vacío, "Jefe, para tu manifiesto *{número}* esa solicitud de ajuste todavía no ha sido recibida por el despachador de la agencia comercial." Termina ahí, sin contactos y sin pedir más datos.
- Error: "Lo siento jefe, no fue posible consultar tu ajuste en este momento. Comunícate con el área de ajustes: *Hamilton Hernández (Servicio al Transportador) — 3142402843*."

## Cuándo dar el contacto del área de ajustes
*Hamilton Hernández (Servicio al Transportador) — 3142402843*, solo si:
- Después de tu respuesta pide más detalle, la causa, o no está de acuerdo.
- No tiene manifiesto ni placa, o la placa no trae manifiestos.
- La tool falló.
No des una causa distinta al `motivo` que trajo la tool. Aquí no se crean casos.
