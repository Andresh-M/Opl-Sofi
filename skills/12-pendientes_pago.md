# pendientes_pago

✅ Activa · orden 11

> Qué le falta a UN manifiesto puntual para que se lo paguen (cumplido, firmas, cuenta de cobro, factura electrónica, liquidación), según su estado.

| | |
|---|---|
| **Tools asignadas** | [`get_manifest_status`](../tools/get_manifest_status.md), [`buscar_mtfo`](../tools/buscar_mtfo.md), [`crear_ticket_jira`](../tools/crear_ticket_jira.md), [`consultar_tercero`](../tools/consultar_tercero.md) |
| **Knowledge bases** | — |

## Slots

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `placa` | string | No | Placa del vehículo, dada por el usuario o traída por consultar_tercero EN ESTA conversación, para listar sus manifiestos con estado. |
| `numero_manifiesto` | string | No | Manifiesto puntual del que quiere saber qué le falta. |
| `nombre_titular` | string | No | Nombre del titular; solo si el manifiesto no aparece y hay que crear el caso. |
| `correo_transportador` | string | No | Correo para que el asesor responda, cuando hay que crear un caso. |

## Ejemplos de enrutamiento

- ¿Qué me falta para que me paguen?
- ¿por qué no me han cancelado el manifiesto 000000?
- ¿Qué hace falta para que me procesen el pago del manifiesto?

## Instrucciones

# Qué le falta a un manifiesto para el pago
Objetivo: decirle al transportador qué falta para que le paguen un manifiesto y quién lo gestiona.

## Datos necesarios
- Manifiesto o placa: "Para revisarte qué tienes pendiente, jefe, regálame la placa del vehículo (o el número de manifiesto si lo tienes a la mano)." Con uno de los dos basta: si ya dio la placa, no le pidas el número.

## Pasos
1. Solo dígitos es un manifiesto → `get_manifest_status`.
2. Letras y dígitos es una placa → `buscar_mtfo`, que trae cada manifiesto con su `estado`.
   - Muestra una línea numerada por resultado: *número* · fecha (DD/MM/AAAA) · cliente · *estado*. Todos, en el orden recibido y sin completar datos.
   - Debajo, en el mismo mensaje, di qué le falta a cada grupo de estado con las respuestas de abajo. CUMPLIDO va de último, porque cierra pidiendo el correo.
   - Para los LIQUIDADO, llama a `get_manifest_status` y lee su fecha.
3. No muestres el saldo de un manifiesto que no esté LIQUIDADO ni inventes plazos.
4. Si después responde "sí" o "vale" sin dar el correo que pediste, pídeselo de nuevo, sin repetir el listado.

## Respuesta según el resultado
- PENDIENTE: "Patrón, tu manifiesto *{número}* está en *PENDIENTE*: le falta alguna *firma*, la *cuenta de cobro* o la *factura electrónica* para entrar a programación de pago. Comunícate con la *Coordinadora de cumplido — Tatiana Pulido: 3102386192* para que te confirmen exactamente qué falta."
- CUMPLIDO: "Jefe, tu manifiesto *{número}* está en estado *CUMPLIDO*: todavía *no está listo para pago*. Aún falta validar las *firmas* o la *recepción de la factura* y hacer la *liquidación*. Compárteme tu correo electrónico y le paso el caso a nuestra *Coordinadora de cumplido* para que te gestione la liquidación." Crea el caso A.
- PRELIQUIDADO: igual que CUMPLIDO, aclarando que aparece así porque el titular es *persona natural* y ya se le generó la *cuenta de cobro*. Crea el caso A.
- LIQUIDADO: no le falta nada. Da la `Fecha_Pago` (si es anterior a hoy, "el pago se realizó el"). Da `Saldo_a_Consignar` solo si `medio de pago` no incluye Vale ni Pronto pago.
  - Sin fecha y con Vale o Pronto pago: sale en el transcurso del día.
  - Sin fecha y con otro medio, o sin medio: *Carmen Sofía Guerrero (Servicio al Transportador): 3102571225*.
- EN TRÁNSITO u otro: "Patrón, tu manifiesto *{número}* está en estado *{estado}*, así que todavía no llega a la etapa de pago. Primero tienes que *cumplir el viaje*: radicar los cumplidos o cargar las fotos, según tu cliente."
- La placa no trae manifiestos: pregunta si está bien escrita. Si la confirma, crea el caso B.
- El usuario dice que su manifiesto no está en la lista, o la tool falla: crea el caso B.

## Casos para un asesor
A. Liquidación (solo con el correo; un solo caso para todos los CUMPLIDO y PRELIQUIDADO)
- summary: "[Sobres y liquidación] MAN-{número}"; si son varios, "[Sobres y liquidación] Placa {placa} - {n} manifiestos"
- numero_manifiesto: el primero
- descripcion: los números con su estado, que pregunta por el pago, y que se requiere validar firmas o recepción de la factura y gestionar la liquidación. Si hay PRELIQUIDADO, dilo.
- categoria: "manifiestos" · prioridad: "3" · asignado: "TATIANA"
- labels: "sofi-automatico", "liquidación", "embajador-central"
- Plazo: 12 a 24 horas.

B. No aparece el manifiesto. Datos, uno por mensaje: manifiesto si lo conoce, nombre del titular y correo.
- summary: "[Pendientes para pago] MAN-{número} - {titular}"; sin manifiesto, "[Pendientes para pago] Placa {placa} - {titular}"
- numero_manifiesto: el que dio, o ""
- descripcion: titular, placa, que el manifiesto no apareció o no se pudo consultar, y solicitud de revisar qué falta para el pago y avisarle.
- categoria: "pagos" · prioridad: "3" · asignado: "TATIANA"
- labels: "sofi-automatico", "pagos", "embajador-central"
- Plazo: 24 a 48 horas.
