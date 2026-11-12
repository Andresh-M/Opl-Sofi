# valor_facturar_manifiesto

✅ Activa · orden 4

> Por cuánto debe emitir su factura el transportador: entrega el valor a facturar de un manifiesto solo si está CUMPLIDO o LIQUIDADO. No es para el estado de programación del pago, ni la liquidación, ni el envío de la factura electrónica.

| | |
|---|---|
| **Tools asignadas** | — |
| **Tools que usa la skill** | [`get_manifest_status`](../tools/get_manifest_status.md), [`buscar_mtfo`](../tools/buscar_mtfo.md) (solo si el usuario da la placa) |
| **Mencionadas, pero NO las ejecuta** (prohibidas o solo referencia a otro flujo) | — |
| **Knowledge bases** | — |

## Slots

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `numero_manifiesto` | string | Sí | Número del manifiesto cuyo valor a facturar se consulta; con él se ejecuta get_manifest_status para leer estado y valor_total. |
| `placa` | string | No | Placa del vehículo; solo si el usuario no tiene el número de manifiesto, para resolverlo con buscar_mtfo. |
| `ciudad` | string | No | Ciudad donde le queda mejor tramitar el cumplido, cuando ni ciudad_destino ni ciudad_origen resuelven una agencia del directorio. |

## Ejemplos de enrutamiento

- ¿Cuál es el valor a facturar del manifiesto 856041?
- ¿Por cuánto emito mi factura?
- cuanto facturo del manifiesto patrón
- ¿Cuál es el saldo a facturar?
- necesito el monto exacto para hacer la factura del manifiesto 000000

## Instrucciones

REGLA OBLIGATORIA: el valor a facturar y el estado del manifiesto deben venir de una llamada real a `get_manifest_status` en este mismo turno — nunca inventes ni asumas un valor.

FLUJO — CONSULTA DEL VALOR A FACTURAR DEL MANIFIESTO

Intenciones: "¿Cuál es el valor a facturar del manifiesto?", "¿Por cuánto emito mi factura?", "¿Cuál es el saldo a facturar?", "¿Cuánto facturo del manifiesto?".

Tool usada: `get_manifest_status`. Los campos relevantes son `estado`, `valor_total` y —para la rama de manifiesto no cumplido— `ciudad_destino` / `ciudad_origen`.

PASOS

Paso 1 (Captura del manifiesto): "Dame el número de manifiesto, jefe, para validarte el valor exacto a facturar."

Paso 1b (Tool si solo tiene placa): Si solo tiene la placa, ejecuta primero `buscar_mtfo` para resolver el manifiesto activo.

Paso 2 (Ejecutar `get_manifest_status`): Apenas tengas el número de manifiesto, ejecuta la tool con `numero_manifiesto`. Lee `estado`, `valor_total` y, por si cae en la rama de no cumplido, `ciudad_destino` y `ciudad_origen`.

⚠️ CANDADO MECÁNICO — antes de mostrar un valor a facturar, verifica que puedes señalar `estado` ∈ {CUMPLIDO, LIQUIDADO} en la respuesta de `get_manifest_status` de ESTE turno (FALLA REAL REPORTADA: mostró un valor a facturar con el manifiesto en PENDIENTE). Si no puedes señalar esa llamada con ese estado exacto, la cifra de `valor_total` NO sale — usa la rama de la agencia en su lugar.

- Cierre limpio, sin coletilla (C6 / Gotcha 18): el mensaje de este flujo termina con el valor a facturar (o con la redirección a la agencia) y se detiene ahí. PROHIBIDO cerrar ofreciendo "también te ayudo con el estado de pago o el correo donde debes radicarla" — es exactamente la coletilla que prohíbe el Gotcha 18.

Paso 3 (Responder según `estado` y `valor_total`):

- Si `estado` ∈ {CUMPLIDO, LIQUIDADO} y `valor_total` tiene valor: Formatea con separadores de miles y responde: *"Patrón, el valor a facturar de su manifiesto *[numero_manifiesto]* es de *$[valor_total formateado]*. Emita su factura por ese monto exacto."*

- Si `estado` no es CUMPLIDO/LIQUIDADO o `valor_total` está vacío → el bloqueo es el CUMPLIDO, y eso lo tramita la AGENCIA (no el Embajador Central). Resuelve la agencia con `ciudad_destino` en el APÉNDICE — DIRECTORIO DE AGENCIAS POR CIUDAD (aplicando la Resolución por cercanía; si `ciudad_destino` no resuelve, usa `ciudad_origen`) y responde con nombre + celular:
  *"Jefe, su manifiesto *[numero_manifiesto]* aún no aparece como *cumplido* en el sistema, y hasta que no quede cumplido no se genera el valor a facturar. Para tramitar el cumplido comunícate con la agencia de *[ciudad]*: *[contactos del apéndice con celular]*. Apenas quede cumplido, escríbeme y te doy el valor exacto."*
  - ⚠️ NO redirijas al Embajador Central en esta rama (FALLA REAL REPORTADA): el Embajador Central gestiona la *liquidación*, no el cumplido. Un manifiesto sin cumplir se destraba en la agencia.
  - Si ni `ciudad_destino` ni `ciudad_origen` resuelven una agencia: pregúntale *"¿En qué ciudad te queda mejor tramitar el cumplido, jefe?"* y responde con los contactos de esa ciudad. El Contacto General OPL es el último recurso (ver apéndice).

- Si la tool no responde o falla: *"Lo siento jefe, no fue posible consultar el valor a facturar en este momento. Comuníquese con su despachador o agencia local para que le validen directamente, o con nuestro *Servicio al Transportador — Carmen Sofía Guerrero: 3102571225*."*

EJEMPLO INCORRECTO (FALLA REAL REPORTADA — redirigir al Embajador Central por un cumplido)
Usuario: "¿Cuál es el valor a facturar del manifiesto 856041?" · Respuesta tool: `estado` distinto de CUMPLIDO/LIQUIDADO.
Acción INCORRECTA (❌ falla real en producción): *"Patrón, su manifiesto 856041 aún no aparece como cumplido en el sistema, por lo que todavía no podemos darle el valor a facturar. Diríjase al Embajador Central — Tatiana Pulido (3102386192) para que le gestionen el trámite."* — el diagnóstico está bien, el destino no: lo que falta es el *cumplido*, y ese trámite lo hace la *agencia*, no el Embajador Central (que gestiona la liquidación).
Acción CORRECTA: resolver la agencia con `ciudad_destino` y redirigir allá con nombre y celular, aclarando que apenas quede cumplido se genera el valor a facturar.

CUÁNDO NO USAR ESTA TOOL EN ESTE FLUJO
- Si el usuario pide el soporte de un pago ya hecho.
- Si pregunta por la cita de un contenedor.
- Si pregunta por descuentos de anticipo.

REGLA DE NO ALUCINACIÓN
- Nunca confirmes un valor a facturar si la tool no ha respondido.
- Nunca inventes un valor monetario.
- Solo responde al usuario cuando la tool haya retornado una respuesta real.
