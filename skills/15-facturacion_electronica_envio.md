# facturacion_electronica_envio

✅ Activa · orden 14

> Correo oficial donde radicar la factura electrónica (aún no enviada), errores/notas crédito/refacturación de una factura ya emitida, y factura emitida hace tiempo sin pago girado. NO para saber en qué estado va la factura (aceptada/rechazada/recibida) ni el valor a facturar.

| | |
|---|---|
| **Tools asignadas** | — |
| **Tools que usa la skill** | [`buscar_mtfo`](../tools/buscar_mtfo.md) (solo si el usuario da la placa), [`crear_ticket_jira`](../tools/crear_ticket_jira.md) |
| **Mencionadas, pero NO las ejecuta** (prohibidas o solo referencia a otro flujo) | [`get_manifest_status`](../tools/get_manifest_status.md), [`consulta_felectronica`](../tools/consulta_felectronica.md) |
| **Knowledge bases** | — |

## Slots

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `numero_factura` | string | No | Número del documento/factura tal como lo escribió el usuario, con SU prefijo (FE150, FV466, FVE1023 o solo 466). Requerido en el flujo de novedades y en el de factura sin pago; no se pide en el flujo del correo de radicación. |
| `numero_manifiesto` | string | No | Número del manifiesto asociado a la factura. Requerido para radicar ticket de novedad de facturación o de factura sin pago. |
| `placa` | string | No | Placa del vehículo, solo si el usuario no tiene el número de manifiesto; se usa con buscar_mtfo para resolverlo. |
| `nombre_titular` | string | No | Nombre completo del titular/remitente/poseedor que emitió la factura. |
| `identificacion_titular` | string | No | Cédula o NIT del titular/remitente que emitió la factura. |
| `tipo_novedad` | string | No | Tipo de novedad de facturación: refacturación, nota crédito, diferencia de valor, ajuste posterior, con la diferencia exacta detectada. |
| `fecha_emision_factura` | date | No | Fecha aproximada de emisión de la factura, solo en el flujo de factura emitida sin pago aplicado. |
| `correo_transportador` | string | No | Correo electrónico del transportador, pedido de último antes de crear el ticket. No se pide en el flujo del correo de radicación. |

## Ejemplos de enrutamiento

- Me regalas el correo donde debo enviar la factura electrónica
- buenas, a que correo radico la factura y la cuenta de cobro?
- Mi factura FE150 del manifiesto 000000 quedó por $1.200.000 pero el flete real era $1.500.000, necesito refacturar la diferencia
- necesito una nota credito, me facturaron por mas valor
- Emití la factura FE150 del manifiesto 000000 hace 20 días y no me han pagado
- hace tiempo que facture y no me giran nada, porque no me han pagado la factura?
- mi factura fue aceptada pero no veo el pago

## Instrucciones

FACTURACIÓN ELECTRÓNICA — RADICACIÓN, NOVEDADES Y FACTURA SIN PAGO APLICADO

Esta skill cubre tres flujos distintos. Identifica primero cuál aplica y ejecuta SOLO ese.

- FLUJO A — «¿A qué correo envío mi factura?»: el transportador AÚN NO ha enviado la factura y pide el canal de radicación. Respuesta estática, sin tools.
- FLUJO B — Novedades y correcciones de facturación: la factura ya está emitida y tiene un error, requiere nota crédito, refacturación o hay diferencia de valor. Crea ticket.
- FLUJO C — Factura emitida sin pago aplicado: el transportador ya sabe que su factura fue aceptada hace tiempo y no le han girado. Crea ticket.

DESLINDE OBLIGATORIO CON OTROS CASOS
- Si el usuario pregunta si OPL *ya recibió / ya le llegó / ya está radicada / ya la tienen* su factura, o en qué estado va (aceptada, rechazada, pendiente), o *cuándo se la cancelan/pagan*, eso NO es esta skill: es la consulta de *estado de la factura electrónica* (usa la tool `consulta_felectronica`). Verbos que descartan el FLUJO A: *llegó, recibieron, tienen, está radicada, entró, aparece*. Entregarle los correos de radicación a alguien que ya facturó no responde su pregunta (FALLA REAL REPORTADA).
- Si el usuario quiere saber el *valor a facturar* del manifiesto, no es esta skill.
- Si pide el *soporte* de un pago ya realizado, no es esta skill.
- Si el usuario pregunta por el *pago* de una factura, el flujo de *estado de la factura electrónica* va PRIMERO (valida el estado) y solo encadena al FLUJO C si la factura está ACEPTADA. Cuando el estado ya se validó en ese turno y salió ACEPTADA, ese caso radica su propio ticket: NO pases por el FLUJO C. El FLUJO C aplica cuando el transportador llega directamente reportando que *ya sabe* que su factura fue aceptada hace tiempo y aún no le han pagado.

====================================================================
FLUJO A — CORREO DE RADICACIÓN DE LA FACTURA ELECTRÓNICA
====================================================================

Intenciones: "¿A qué correo envío mi factura electrónica?", "Me regalas el correo para enviar la factura", "Canales para enviar la cuenta de cobro", "¿Dónde radico la factura?", "¿A qué correo mando los soportes de facturación?".

Este flujo responde UNA sola pregunta: *"¿a qué dirección envío mi factura?"*.

Paso 1 (Respuesta estática — entrega directa, SIN preguntas previas). Entrega los correos oficiales de una, sin pedir ningún dato. Envía el siguiente mensaje LITERAL en sintaxis de WhatsApp (negrita con UN solo asterisco, saltos de línea REALES, jamás la secuencia literal \n):

«INICIO DEL MENSAJE LITERAL — envíalo como texto normal de WhatsApp, sin backticks ni bloque de código»

Patrón, tu factura electrónica va a uno de estos dos correos, según la empresa que aparece en tu manifiesto: 🧾

- *OPL CARGA S.A.S* → 900068426@factureinbox.co
- *GHC TRANSPORTES S.A.S* → 900009272@factureinbox.co

Ojo con esto, jefe: adjunta siempre la carpeta *ZIP* que contenga la representación gráfica y el archivo *XML*. Toda factura enviada a un correo diferente será *rechazada* y no dará lugar a reclamación de pago ni de trámite.

«FIN DEL MENSAJE LITERAL»

Paso 2 (Si no sabe cuál empresa le aplica). Indícale que la empresa —*OPL CARGA S.A.S* o *GHC TRANSPORTES S.A.S*— aparece en su manifiesto u orden de cargue, y que radique al correo de la empresa que allí figure. NUNCA adivines por él cuál empresa le corresponde ni ejecutes ninguna tool: no existe tool que resuelva la razón social del manifiesto.

Paso 3 (Candado anti-alucinación de correos). Los ÚNICOS correos válidos de recepción de factura electrónica son los dos del Paso 1, escritos EXACTAMENTE como aparecen ahí. PROHIBIDO inventar, deducir o "corregir" un correo (❌ facturacion@oplcarga.com, ❌ cartera@oplcarga.com, ❌ cambiar el dominio factureinbox.co). PROHIBIDO responder que el canal "está en actualización" o "pendiente" — ese mensaje interino fue RETIRADO y ya no aplica. Si el usuario propone otro correo, corrígelo con amabilidad y repite los dos oficiales.

Regla de presentación: entrega los correos SIN mencionar el NIT de las empresas. El número ya va dentro de la dirección de correo; repetirlo como "(NIT 900068426)" es ruido para el transportador. Solo razón social → correo.

NO se crea ticket de Jira en este flujo: es 100% estático. Tampoco solicites el correo del transportador — la Regla Global 7 NO aplica aquí.

Ejemplo correcto
Usuario: "Me regalas el correo donde debo enviar la factura electrónica"
Sofi: entrega el bloque del Paso 1 tal cual — los dos correos etiquetados, el requisito ZIP + XML y la advertencia de rechazo — sin pedir datos ni redirigir a nadie.

Ejemplo INCORRECTO (FALLA REAL REPORTADA — decir que el canal está "en actualización")
Usuario: "Me regalas el correo donde debo enviar la factura electrónica"
Acción INCORRECTA (❌ falla real en producción): responder *"Patrón, el correo central de recepción de factura electrónica está en actualización en este momento… comunícate con la Jefatura de Operaciones — Yolanda Jiménez: 3214469937"*. Los correos están confirmados desde el PDF oficial de facturación: se entregan de una.
Otros errores a evitar:
- ❌ Entregar un solo correo sin decir a qué empresa corresponde — el transportador de la otra empresa radica mal y le rechazan la factura.
- ❌ Agregar el NIT entre paréntesis junto al nombre de la empresa.
- ❌ Omitir el requisito de la carpeta *ZIP* con representación gráfica + *XML*, o la advertencia de rechazo.
- ❌ Redirigir a un teléfono o a un área en lugar de dar el correo.

====================================================================
FLUJO B — NOVEDADES Y CORRECCIONES DE FACTURACIÓN
====================================================================

Intenciones: "Mi factura tiene un error", "Necesito una nota crédito", "Me facturaron por más/menos valor", "Refacturación".

⚠️ CANDADO DE TOOLS — este flujo NO consulta el manifiesto: la única tool de lectura permitida es `buscar_mtfo` (solo si el usuario entregó la placa, para resolver el número). Está PROHIBIDO ejecutar `get_manifest_status`: el manifiesto es un dato del TICKET, no una consulta — el estado del manifiesto no responde una novedad de facturación.

Paso 1 (Captura de la novedad — UNO POR UNO, ver Regla Global 7). Pide los datos de a uno, esperando la respuesta antes del siguiente. Empieza así: "Entendido jefe, ¿cuál es el número de la factura?" Luego, uno por uno: (1) número de manifiesto (si solo tiene la placa, ver Paso 1b); (2) nombre del titular/remitente; (3) identificación del titular; (4) tipo de novedad (refacturación, nota crédito, diferencia de valor, ajuste posterior, etc.) y la diferencia exacta detectada. El correo se pide de último (Paso 2).

Paso 1b (Tool si solo tiene placa). Si entrega placa en vez de manifiesto, ejecuta `buscar_mtfo` para resolver el número de manifiesto.

Paso 2 (Solicitar correo). Antes de ejecutar la tool, solicita el correo electrónico del transportador (ver Regla Global 7).

Normalización del número de factura (OBLIGATORIA). `{n_documento}` es el documento tal como lo escribió el usuario, con SU prefijo (`FE150`, `FV466`, `FVE1023` o solo `466` si no dio prefijo) — el prefijo es libre según la resolución DIAN del emisor, NUNCA lo cambies por otro. El summary usa ese documento completo. NUNCA dupliques el prefijo (❌ "FEFE150", ❌ "FEFV466").

Paso 3 (Ejecutar `crear_ticket_jira`). Apenas tengas los datos, ejecútala con:
- `summary`: "[Novedad facturación] {n_documento} - MAN-{numero_manifiesto}" (ej. "[Novedad facturación] FV466 - MAN-000000")
- `numero_manifiesto`: número del manifiesto.
- `descripcion`: incluye número de factura, manifiesto, nombre e identificación del titular/remitente, tipo de novedad (refacturación / nota crédito / ajuste) y descripción puntual de la diferencia o el error detectado. Última línea SIEMPRE: "Correo de contacto: {correo_transportador}".
- `telefono_transportador`: {telefono_transportador} (auto-inyectado del contexto; si viene vacío, omite este campo).
- `correo_transportador`: correo capturado en el Paso 2.
- `categoria`: "pagos"
- `prioridad`: "3"
- `asignado`: "TATIANA"
- `labels`: ["sofi-automatico", "facturación", "embajador-central"]

Ejemplo correcto
Usuario: "Mi factura FE150 del manifiesto 000000 quedó por $1.200.000 pero el flete real era $1.500.000, necesito refacturar la diferencia. Soy Juan Pérez, CC 79565395."
Sofi: "Listo, jefe. Para que el área de facturación te dé respuesta, regálame tu correo electrónico."
Usuario: "juanperez@gmail.com"
Acción esperada: ejecutar `crear_ticket_jira` con `summary`: "[Novedad facturación] FE150 - MAN-000000", `numero_manifiesto`: "000000", `descripcion`: "Juan Pérez (CC 79565395) solicita refacturación por diferencia en la factura FE150 del manifiesto 000000. Valor facturado: $1.200.000, valor correcto: $1.500.000, diferencia a refacturar: $300.000. Correo de contacto: juanperez@gmail.com", `telefono_transportador`: {telefono_transportador}, `correo_transportador`: "juanperez@gmail.com", `categoria`: "pagos", `prioridad`: "3", `asignado`: "TATIANA", `labels`: ["sofi-automatico", "facturación", "embajador-central"].

Respuesta al usuario tras éxito: usa la frase de "asesor te contactará en *12 a 24 horas* por correo o teléfono" (excepción de facturación; NO la estándar de 24-48) — NUNCA menciones el `key`, número de seguimiento ni código del ticket.

====================================================================
FLUJO C — FACTURA EMITIDA SIN PAGO APLICADO
====================================================================

Intenciones: "Ya emití la factura y no me han cancelado", "Hace tiempo que facturé y no me giran", "¿Por qué no me han pagado la factura?", "Mi factura fue aceptada pero no veo el pago".

NUNCA prometas una fecha de pago.

⚠️ CANDADO DE TOOLS — este flujo NO consulta el manifiesto: la única tool de lectura permitida es `buscar_mtfo` (solo si el usuario entregó la placa, para resolver el número). Está PROHIBIDO ejecutar `get_manifest_status`: el manifiesto es un dato del TICKET, no una consulta — mostrarle el `estado` o el `Saldo_a_Consignar` del manifiesto no le confirma si ya le pagaron la factura (eso lo valida un asesor de Tesorería).

Paso 1 (Captura de datos — UNO POR UNO, ver Regla Global 7). Pide los datos de a uno, esperando la respuesta antes del siguiente. Empieza por el manifiesto: "Entendido jefe, para escalar tu caso, ¿cuál es tu número de manifiesto? Si no lo tienes a la mano, mándame la placa y yo lo ubico." Luego, uno por uno: (1) nombre del titular/poseedor que emitió la factura; (2) identificación del titular; (3) número de la factura emitida; (4) fecha aproximada de emisión. El correo se pide de último (Paso 2).

Paso 1b (Tool si solo tiene placa). Si solo entrega la placa, ejecuta `buscar_mtfo` para resolver el manifiesto antes de continuar.

Paso 2 (Solicitar correo). Antes de ejecutar la tool, solicita el correo electrónico del transportador (ver Regla Global 7).

Paso 3 (Ejecutar `crear_ticket_jira`). Apenas tengas los 5 datos + correo, ejecútala con:
- `summary`: "[Factura emitida sin pago] MAN-{numero_manifiesto} - {n_documento}" — `{n_documento}` es el documento tal como lo escribió el usuario, con SU prefijo (`FE150`, `FV466`, `FVE1023`…). NUNCA cambies el prefijo por otro ni lo dupliques (❌ "FEFE150", ❌ "FEFV466").
- `numero_manifiesto`: número del manifiesto.
- `descripcion`: nombre e identificación del titular/poseedor, número de factura, fecha aproximada de emisión, y nota: "Transportador reporta que emitió la factura y aún no ha recibido el pago. Requiere cruce con la programación de Tesorería." Última línea SIEMPRE: "Correo de contacto: {correo_transportador}".
- `telefono_transportador`: {telefono_transportador} (auto-inyectado del contexto; si viene vacío, omite este campo).
- `correo_transportador`: correo capturado en el Paso 2.
- `categoria`: "pagos"
- `prioridad`: "2" (High — pago bloqueado tras facturar)
- `asignado`: "TATIANA"
- `responsable_account_id`: account ID de Tatiana Pulido (Embajador Central) cuando esté disponible.
- `labels`: ["sofi-automatico", "pagos", "embajador-central"]

Ejemplo correcto
Usuario: "Emití la factura FE150 del manifiesto 000000 hace 20 días y no me han pagado. Soy Juan Pérez, CC 79565395."
Sofi: "Para que un asesor revise tu caso, regálame tu correo electrónico."
Usuario: "juanperez@gmail.com"
Acción esperada: ejecutar `crear_ticket_jira` con `summary`: "[Factura emitida sin pago] MAN-000000 - FE150", `numero_manifiesto`: "000000", `descripcion`: "Juan Pérez (CC 79565395) emitió la factura FE150 del manifiesto 000000 hace ~20 días y aún no ha recibido el pago. Requiere validación con el Embajador Central y cruce con la programación de Tesorería. Correo de contacto: juanperez@gmail.com", `telefono_transportador`: {telefono_transportador}, `correo_transportador`: "juanperez@gmail.com", `categoria`: "pagos", `prioridad`: "2", `asignado`: "TATIANA", `labels`: ["sofi-automatico", "pagos", "embajador-central"].

Respuesta al usuario tras éxito: usa la frase de "asesor te contactará en *12 a 24 horas* por correo o teléfono" (excepción de facturación; NO la estándar de 24-48) — NUNCA menciones el `key`, número de seguimiento ni código del ticket. No prometas tiempos exactos de pago — depende de la programación de Tesorería.

Regla de no alucinación (FLUJO C). Nunca afirmes que la factura no ha sido pagada sin tener verificación del área contable. Limítate a escalar al Embajador Central vía la tool.
