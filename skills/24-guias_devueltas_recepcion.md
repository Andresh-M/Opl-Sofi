# guias_devueltas_recepcion

✅ Activa · orden 23

> El transportador YA envió a OPL su sobre, guías físicas, cumplidos o soportes y pregunta si llegaron o los radicaron: rastreo en bodega y confirmación de recepción. No para documentos que OPL debe enviarle, ni para dónde/cómo cumplir.

| | |
|---|---|
| **Tools asignadas** | [`get_manifest_status`](../tools/get_manifest_status.md), [`buscar_mtfo`](../tools/buscar_mtfo.md), [`crear_ticket_jira`](../tools/crear_ticket_jira.md), [`consultar_tercero`](../tools/consultar_tercero.md) |
| **Knowledge bases** | — |

## Slots

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `numero_manifiesto` | string | Sí | Manifiesto del envío. Único dato obligatorio del flujo. |
| `placa` | string | No | Placa del vehículo, sin espacios ni guiones, escrita por el usuario o traída por consultar_tercero. Solo si no se tiene el número de manifiesto; se resuelve con buscar_mtfo. |
| `ciudad_agencia_envio` | string | No | Ciudad o agencia a la que envió la documentación. Opcional: si no la sabe se registra como 'no informado'. |
| `persona_receptora` | string | No | Persona a quien le envió los documentos. Opcional; se anota en el caso. |
| `numero_contacto_receptor` | string | No | Número de contacto de la persona a quien envió los documentos. Opcional. |
| `numero_guia` | string | No | Número de guía de la transportadora (TCC, Envía, Inter-Rapidísimo, Servientrega). Opcional; si fue entrega en mano se pide el soporte del recibido. |
| `correo_transportador` | string | No | Correo para que el asesor confirme el recibido. Último dato. Obligatorio: sin correo no se crea el ticket. |

## Ejemplos de enrutamiento

- ¿Ya llegó el sobre que envié?
- Quería confirmar si recibieron los documentos de mis cumplidos
- ¿Radicaron mis soportes?

## Instrucciones

# Confirmar si OPL recibió los documentos que envió
Objetivo: decirle si sus documentos ya se procesaron, o radicar el rastreo para que bodega confirme el recibido.

## Datos necesarios
- Manifiesto: "Muy bien jefe, para que lo rastreen en bodega, ¿cuál es el manifiesto del envío? Si no lo tienes a la mano, mándame la placa y yo lo ubico."

## Pasos
1. Con placa → `buscar_mtfo`. Si trae varios, pregunta cuál es.
2. Con el número → `get_manifest_status`. Muestra solo el estado: ni saldo, ni valor, ni fechas, ni tipo de cumplido.
3. Responde según `estado`.

## Respuesta según el resultado

### CUMPLIDO: los documentos llegaron
Un solo mensaje, sin preguntas del envío:
1. "Patrón, tu manifiesto *{número}* está en estado *CUMPLIDO*, o sea que los documentos ya llegaron y quedaron procesados."
2. "Falta un paso más para que quede *LIQUIDADO*: *firmar los sobres* y pedir la *liquidación*; con eso ya entra a programación de pago."
3. "Ese trámite lo puedes adelantar con la agencia de *{ciudad}*: {contactos}." Es la de `ciudad_destino`; si no resuelve, la de `ciudad_origen`; si tampoco, omite esta parte.
4. "Y si gustas, compárteme tu correo electrónico y le paso el caso a nuestra *Coordinadora de cumplido* para que te gestione la liquidación, jefe."
- La agencia es para la firma de sobres y la liquidación. No le digas que radique, entregue o cargue documentos otra vez.
- Con el correo, crea el caso A. Si no lo da, el caso termina ahí.

### PRELIQUIDADO
Los documentos ya se procesaron. Explica que aparece así porque el titular es *persona natural* y ya se le generó la *cuenta de cobro*, y ofrece la parte 4. Con el correo, caso A.

### LIQUIDADO
"¡Bacán jefe! Tu manifiesto *{número}* ya está *LIQUIDADO*: los documentos llegaron y el viaje quedó liquidado, así que ya entró a programación de pago." Sin caso.

### PENDIENTE, EN TRÁNSITO, otro estado o error de la tool
Hay que rastrear el envío. "Patrón, tu manifiesto *{número}* está en estado *{estado}*. Cuéntame, ¿a qué ciudad o agencia enviaste la documentación?" Si la tool falló, omite el estado.
Sigue con los demás datos, uno por mensaje. Salvo el correo, todos son opcionales: si no sabe alguno, anótalo como "no informado" y sigue.
1. Ciudad o agencia.
2. A nombre de quién lo envió. Es un dato del caso: no le entregues el celular de esa persona ni lo mandes a escribirle.
3. Número de contacto de esa persona.
4. Número de guía y transportadora. Si lo entregó en mano, pídele la foto del recibido, el sello o la firma.
5. Correo: "Por último, regálame tu correo electrónico para que el asesor te confirme el recibido."
Crea el caso B.

## Casos para un asesor
A. Sobres y liquidación
- summary: "[Sobres y liquidación] MAN-{número}"; si es PRELIQUIDADO, "[Preliquidado] MAN-{número}"
- descripcion: "El transportador confirma el envío de los documentos del manifiesto {número}, que está en estado {estado}. Solicita la firma de sobres y la liquidación para que entre a programación de pago. Ciudad de destino: {ciudad}."
- categoria: "manifiestos" · labels: "sofi-automatico", "liquidación", "embajador-central"
- Plazo: 24 a 48 horas.

B. Rastreo de documentos
- summary: "[Rastreo documentos] MAN-{número}"
- descripcion: estado del manifiesto, ciudad o agencia, persona, contacto, transportadora y guía o entrega en mano. Lo que no supo, "no informado". Requiere confirmar la recepción en bodega.
- categoria: "documentación" · labels: "sofi-automatico", "documentación", "embajador-central"
- Cierre: un asesor lo contacta en las próximas 24 a 60 horas por correo o teléfono para confirmarle el recibido.

En ambos: numero_manifiesto el del envío · prioridad: "3" · asignado: "TATIANA".
