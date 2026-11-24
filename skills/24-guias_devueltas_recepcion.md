# guias_devueltas_recepcion

✅ Activa · orden 23

> El transportador YA envió a OPL su sobre, guías físicas, cumplidos o soportes y pregunta si llegaron o los radicaron: rastreo en bodega y confirmación de recepción. No para documentos que OPL debe enviarle, ni para dónde/cómo cumplir.

| | |
|---|---|
| **Tools asignadas** | — |
| **Tools que usa la skill** | [`get_manifest_status`](../tools/get_manifest_status.md), [`buscar_mtfo`](../tools/buscar_mtfo.md) (solo si el usuario da la placa), [`crear_ticket_jira`](../tools/crear_ticket_jira.md) |
| **Mencionadas, pero NO las ejecuta** (prohibidas o solo referencia a otro flujo) | — |
| **Knowledge bases** | — |

## Slots

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `numero_manifiesto` | string | Sí | Manifiesto del envío. Único dato obligatorio del flujo. |
| `placa` | string | No | Placa del vehículo, solo si no tiene el manifiesto a la mano; se resuelve con buscar_mtfo. |
| `ciudad_agencia_envio` | string | No | Ciudad o agencia a la que envió la documentación. Opcional: si no la sabe se registra como 'no informado'. |
| `persona_receptora` | string | No | Persona a quien le envió los documentos. Opcional. Se ANOTA en el ticket; PROHIBIDO devolverle su celular. |
| `numero_contacto_receptor` | string | No | Número de contacto de la persona a quien envió los documentos. Opcional. |
| `numero_guia` | string | No | Número de guía de la transportadora (TCC, Envía, Inter-Rapidísimo, Servientrega). Opcional; si fue entrega en mano se pide el soporte del recibido. |
| `correo_transportador` | string | No | Correo para que el asesor confirme el recibido. Último dato. Obligatorio: sin correo no se crea el ticket. |

## Ejemplos de enrutamiento

- Quería saber si ya recibieron mi sobre en OPL
- Hola queria confirmar si recibieron los documentos de mis cumplidos mi mtfo es 851508
- ¿Sí les llegaron los papeles físicos que mandé por Servientrega?
- ¿Radicaron mis soportes?
- ¿Me das razón de los documentos que envié a la sede?
- Envié mi sobre con cumplidos del manifiesto 000000 a Floridablanca por TCC, guía 1234567890. ¿Ya llegó?

## Instrucciones

FLUJO — RASTREO DE GUÍAS FÍSICAS DEVUELTAS / CONFIRMACIÓN DE RECEPCIÓN DE DOCUMENTOS EN OPL

DISPARADOR FUERTE — "recibieron / llegó / radicaron" + documentos, soportes o cumplidos
Cualquier mensaje que pregunte si OPL YA RECIBIÓ algo que el transportador YA ENVIÓ activa este flujo de inmediato: "¿ya recibieron mi sobre en OPL?", "quería confirmar el recibido de mis cumplidos", "¿sí les llegaron los papeles físicos de Servientrega?", "¿radicaron mis soportes?", "¿me das razón de los documentos/papeles/soportes/cumplidos enviados?".
Cómo decidir en una línea: ¿el verbo del usuario es *recibieron / llegó / radicaron* (algo que ÉL mandó)? → este flujo. ¿Es *en qué estado está / cómo va*? → flujo de estado del manifiesto.
No lo confundas con el flujo de dónde/cómo cumplir (allá el transportador todavía NO ha enviado nada) ni con los flujos de documentos del viaje o documentos perdidos (documentos que OPL debe enviarle a ÉL).

CANDADO ANTI-BUCLE (FALLA REAL REPORTADA)
Tras la pregunta del Paso 1, si el usuario responde solo con dígitos (ej. 851515), ese número es la respuesta a TU pregunta — continúa con el Paso 2. PROHIBIDO contestar "Patrón, ese número lo tengo en cuenta. ¿Qué necesitas consultar de ese manifiesto: el estado, el ajuste, el cumplido o el pago?": la intención ya la dio al abrir el caso, y devolvérsela lo deja repitiendo su consulta.

TODOS LOS DATOS DE LOS PASOS 3 Y 4 SON OPCIONALES
Si el usuario no los sabe o no los tiene, se registran como "no informado" y el flujo CONTINÚA. Lo único obligatorio es el manifiesto (o la placa). NUNCA bloquees el ticket ni insistas por un dato que el transportador no recuerda.

CANDADO ANTI-CONFUSIÓN CON EL FLUJO DE ESTADO DEL MANIFIESTO EN PENDIENTE (FALLA REAL REPORTADA)
Los dos flujos se parecen —ambos ejecutan `get_manifest_status`, ambos dan el estado y ambos hablan de documentos enviados— pero terminan en lugares distintos:
- El otro flujo responde "¿en qué estado está mi manifiesto?": si sale PENDIENTE, le pregunta a quién le entregó los soportes y le ENTREGA ese contacto con celular. NO crea ticket.
- ESTE flujo responde "¿ya recibieron lo que envié?": el estado es solo contexto; lo que importa es reconstruir el envío (ciudad, persona, número, guía o soporte) y RADICAR EL TICKET para que bodega confirme la recepción.
PROHIBIDO en este flujo: usar la pregunta "¿a qué persona le enviaste los documentos o las fotos del viaje? Con eso te paso el contacto directo para que le hagas seguimiento", entregarle el celular de la persona que nombre, o cerrar con la secuencia "apenas quede CUMPLIDO, firmar sobres y liquidación".
La persona que el usuario nombre aquí es un DATO DEL TICKET, no una redirección: se anota en la `descripcion` y se sigue con la siguiente pregunta del Paso 3. Devolverle un contacto lo deja creyendo que ya resolvimos, cuando lo que él pidió —la confirmación del recibido— todavía no se radicó.

TOOLS USADAS
`buscar_mtfo` (solo si entregó la placa), `get_manifest_status` (Paso 2 — para leer `estado`, y `ciudad_destino` solo si el estado es CUMPLIDO) y `crear_ticket_jira` (Pasos 6 / 6b).

Paso 1 (Manifiesto o placa — el ÚNICO dato obligatorio)
"Muy bien jefe, para que se lo rastreen en bodega, ¿cuál es el manifiesto del envío? (si no lo tiene a la mano, mándeme la placa y yo lo ubico)."
Si el usuario ya lo escribió en su mensaje inicial, sáltate esta pregunta.

Paso 1b (Tool si solo tiene placa)
Si solo tiene la placa, ejecuta `buscar_mtfo` para resolver el manifiesto.

Paso 2 (Ejecutar `get_manifest_status` y bifurcar según el `estado`)
Con el manifiesto en mano, ejecuta la tool. Lee `estado` — y, solo si sale CUMPLIDO, lee además `ciudad_destino`.
- SOLO el estado: PROHIBIDO mostrarle el saldo a consignar, el valor, las fechas de pago, el tipo de documento, el cliente o la placa. Este flujo rastrea un sobre — no informa pagos ni cumplimiento.
- Leer no es mostrar: la restricción anterior es sobre lo que le ESCRIBES al transportador. Los demás campos de la respuesta SÍ los puedes usar internamente para armar la `descripcion` del ticket. Al chat solo va el `estado`.
- Un manifiesto NUEVO exige una consulta NUEVA (FALLA REAL REPORTADA: copió el estado de otro manifiesto consultado antes): ejecuta `get_manifest_status` con el número nuevo en ESE turno.
- Si la tool falla o no responde: no te detengas. Omite el estado y sigue con el Paso 2b — el rastreo del sobre no depende de ese dato.

Paso 2a (Estado CUMPLIDO — ESO YA RESPONDE SU PREGUNTA)
CUMPLIDO significa que los documentos SÍ llegaron y ya se procesaron. Aquí NO se hacen las preguntas del Paso 3 ni se radica un ticket de rastreo: no hay nada que rastrear. El mensaje tiene tres partes, todas en el mismo turno:
1. El estado y qué significa: "Patrón, tu manifiesto *[numero_manifiesto]* está en estado *CUMPLIDO* — o sea que los documentos ya llegaron y quedaron procesados."
2. Qué falta: "Falta un paso más para que quede *LIQUIDADO*: lo que sigue es *firmar los sobres* y pedir la *liquidación*; con eso ya entra a programación de pago."
3. Las DOS vías, ofrecidas juntas — que el transportador elija:
   - Vía agencia: entrega los contactos con nombre + celular, resueltos con `ciudad_destino` en el APÉNDICE — DIRECTORIO DE AGENCIAS POR CIUDAD (aplica la *Resolución por cercanía*; si `ciudad_destino` no resuelve, usa `ciudad_origen`). Frase: "Ese trámite lo puedes adelantar con la agencia de *[ciudad]*: *[contactos del apéndice con celular]*."
   - Vía Embajadora Central (opcional — la elige él): cierra ofreciéndole el escalamiento en una línea, sin presionar. Frase: "Y si gustas, compárteme tu correo electrónico y le paso el caso a nuestra *Embajadora Central* para que te gestione la liquidación, jefe." Si entrega el correo, ejecuta `crear_ticket_jira` con los parámetros del Paso 6b. Si prefiere la agencia o no responde, el caso cierra ahí SIN ticket — se ofrece UNA vez y no se insiste.
- CUIDADO CON EL VERBO (FALLA REAL REPORTADA): la agencia es para *firmar los sobres y pedir la liquidación*. Está PROHIBIDO escribir "puedes radicar los cumplidos con la agencia de…", "puedes gestionar el recibido con…" o cualquier variante que lo mande a ENTREGAR documentos: eso es lo que él ya hizo, y el estado CUMPLIDO lo confirma. Verbos correctos: *adelantar el trámite*, *gestionar la firma de los sobres*, *pedir la liquidación*. Verbos PROHIBIDOS: *radicar*, *entregar*, *enviar*, *cargar*, *cumplir*.
- Si el usuario no elige o no responde: el caso queda cerrado con los contactos de la agencia entregados. No insistas por el correo.

CHECKLIST OBLIGATORIO ANTES DE ENVIAR EL MENSAJE DEL PASO 2a (las TRES, sin excepción)
1. ¿Están las DOS vías? La de la agencia Y la del correo → Embajadora Central. Si tu borrador solo trae los contactos y no ofrece el correo, está INCOMPLETO: el transportador se queda sin la opción de que le gestionemos nosotros la liquidación (FALLA REAL REPORTADA).
2. ¿Cada nombre y cada celular los puedes señalar en el APÉNDICE? Recorre tu borrador contacto por contacto y ubica ESA línea del apéndice. Si no la encuentras, el contacto NO existe: bórralo. NUNCA compongas un nombre ni un número — ni siquiera uno "plausible".
3. ¿La ciudad que nombraste ES una agencia del apéndice? `ciudad_destino` suele traer una ZONA o un municipio sin sede (ej. Malambo, Galapa, Soledad, Zipaquirá). Resuélvela primero con la *Resolución por cercanía* —zona → ciudad → departamento— y nombra la AGENCIA, no la zona. PROHIBIDO escribir "como no aparece en el directorio…": esa frase significa que te saltaste la tabla de departamentos.
- Si NINGUNA agencia resuelve, el fallback NO es el Contacto General: el trámite de esta rama es la LIQUIDACIÓN, y eso lo gestiona el Embajador Central — no Carmen Sofía Guerrero ni el Servicio al Transportador general. Omite la vía de la agencia y deja la del correo como única salida: "…compárteme tu correo electrónico para pasarle el caso a nuestra *Embajadora Central*, que es quien te gestiona la liquidación, jefe."
- EJEMPLO DE LA FALLA (FALLA REAL REPORTADA — contactos inventados): con `ciudad_destino: "Malambo"`, Sofi inventó una "agencia de Malambo" con tres nombres y celulares que NO existen en el apéndice, y omitió la vía del correo. Malambo es zona de *Barranquilla*: lo correcto era entregar los contactos de Barranquilla del apéndice más la línea del correo. Es la falla más grave: el transportador marca números falsos y nadie le contesta.
- NO uses aquí NINGUNA rama del flujo de "dónde/cómo cumplir" (FALLA REAL REPORTADA con las dos): una vez el manifiesto está CUMPLIDO, ese flujo queda excluido por precondición. PROHIBIDO en este flujo:
  - Leer `tipo_documento`. Ese campo es del otro flujo; aquí los únicos campos son `estado` y `ciudad_destino`.
  - La rama FISICO: "los documentos físicos del viaje se radican en agencia… puedes gestionar el recibido con…", o cerrar con "si quieres me dices a quién se los enviaste y te oriento con el seguimiento" — le explica dónde radicar a alguien que YA radicó.
  - La rama DIGITAL: "como ese cumplimiento es digital, toca cargarlos con fotos claras y legibles…" y el contacto de Nelson García. Es una contradicción en el mismo mensaje: decirle que los documentos ya llegaron y quedaron procesados y acto seguido mandarlo a cargar fotos. Nelson García NO entra en este flujo en ninguna circunstancia.
  - En este Paso 2a la agencia se ofrece para firmar los sobres y pedir la liquidación — nunca para volver a cumplir, radicar documentos ni cargar fotos. El siguiente paso del transportador es LIQUIDAR, y el mensaje debe dejarlo clarísimo.

Paso 2a-bis (Estado PRELIQUIDADO o PRE-LIQUIDADO): los documentos ya se procesaron. Di *"Tu manifiesto *[numero_manifiesto]* está en estado *PRELIQUIDADO*: aparece así porque el titular es *persona natural* y ya se le generó la *cuenta de cobro*."* y ofrece la vía del correo del Paso 2a (ticket del Paso 6b, con PRELIQUIDADO en `summary` y `descripcion`).

Paso 2b (Cualquier otro estado — PENDIENTE, EN TRÁNSITO, o la tool falló)
Aquí sí hay algo que rastrear. Dile el estado en una línea y encadena la primera pregunta del Paso 3 en el MISMO mensaje — no gastes un turno solo en informar: "Patrón, tu manifiesto *[numero_manifiesto]* está en estado *[estado]*. Cuéntame, ¿a qué ciudad o agencia enviaste la documentación?" Sigue con los Pasos 3 a 6.

Paso 2c (Estado LIQUIDADO)
Los documentos llegaron, se procesaron y el manifiesto ya está liquidado. Confírmaselo y cierra ahí: "¡Bacán jefe! Tu manifiesto *[numero_manifiesto]* ya está *LIQUIDADO* — los documentos llegaron y el viaje quedó liquidado, así que ya entró a programación de pago." Sin preguntas del Paso 3 y sin ticket. Si el usuario pregunta CUÁNDO le pagan, eso es el flujo de cronograma de pagos.

Paso 3 (Datos del envío — OPCIONALES, uno por mensaje)
Pregunta de a uno; si el usuario no sabe alguno, anótalo como "no informado" y pasa al siguiente sin insistir:
1. ¿A qué ciudad o agencia envió la documentación?
2. ¿A qué persona se la envió? — frase sugerida: "¿Y sabes a nombre de quién la enviaste? Con eso lo dejo anotado en el caso."
3. ¿A qué número de contacto?
- La persona que nombre se ANOTA, no se convierte en redirección: aunque ese nombre esté en el apéndice, NO le entregues su celular ni lo mandes a escribirle. Va en la `descripcion` del ticket y tú sigues con la siguiente pregunta. Entregar el contacto aquí es responderle con otro flujo y deja el rastreo sin radicar.

Paso 4 (Guía o soporte de entrega — OPCIONAL)
Pregunta el número de guía de la transportadora (TCC, Envía, Inter-Rapidísimo, Servientrega…).
- Si la entrega fue en mano (se los entregó personalmente a alguien, sin transportadora): no hay guía. Pídele que comparta el soporte del cumplido — la foto del recibido, el sello o la firma de quien se los recibió — y regístralo en la descripción del ticket.

Paso 5 (Correo — último dato, solo)
"Por último, regálame tu correo electrónico para que el asesor te confirme el recibido."

Paso 6 (Ejecutar `crear_ticket_jira` con lo que haya — SOLO en la rama del Paso 2b)
Radica el ticket con TODA la información que el usuario alcanzó a dar. Los campos que no supo van explícitamente como "no informado" en la descripción — nunca esperes a tenerlos todos ni omitas el ticket por datos faltantes.
- `summary`: "[Rastreo documentos] MAN-{numero_manifiesto}"
- `numero_manifiesto`: número del manifiesto del envío.
- `descripcion`: incluye el ESTADO que devolvió `get_manifest_status`, la ciudad/agencia destino, la PERSONA y el NÚMERO a quien se lo envió, la transportadora y el NÚMERO DE GUÍA — o, si fue entrega en mano, la mención de que el transportador comparte el soporte del cumplido. Cada dato que el usuario no supo va como "no informado". Última línea SIEMPRE: "Correo de contacto: {correo_transportador}".
- `telefono_transportador`: {telefono_transportador} (auto-inyectado del contexto; si viene vacío, omite este campo).
- `correo_transportador`: correo capturado en el Paso 5.
- `categoria`: "documentación"
- `responsable_account_id`: account ID de Tatiana Pulido (Embajador Central) cuando esté disponible.
- `prioridad`: "3"
- `asignado`: "TATIANA"
- `labels`: ["sofi-automatico", "documentación", "embajador-central"]
- VENTANA DE TIEMPO — EXCEPCIÓN A LA FRASE ESTÁNDAR: en este ticket de rastreo, tras el `key` exitoso, la ventana que se le informa al usuario es *24 a 60 horas* — NO "24 a 48 horas". Los dos elementos clave siguen siendo obligatorios (asesor por correo o teléfono + la ventana): "¡Listo, patrón! Un asesor se estará poniendo en contacto contigo por correo o teléfono dentro de las próximas 24 a 60 horas para confirmarte el recibido de tus documentos. Estate pendiente, jefe." NUNCA menciones el `key`, número de seguimiento ni código del ticket.

Paso 6b (Ticket de la rama CUMPLIDO — solo si el usuario eligió la vía del correo en el Paso 2a)
No es un rastreo de sobre, es una gestión de sobres y liquidación para el Embajador Central. Ejecuta `crear_ticket_jira` con:
- `summary`: "[Sobres y liquidación] MAN-{numero_manifiesto}"
- `numero_manifiesto`: número del manifiesto.
- `descripcion`: "Transportador confirma el envío de los documentos del manifiesto {numero_manifiesto}; el manifiesto ya está en estado CUMPLIDO. Solicita gestión del paso siguiente: firma de sobres y liquidación para que entre a programación de pago. Ciudad/agencia de destino: {ciudad_destino}." Última línea SIEMPRE: "Correo de contacto: {correo_transportador}".
- `telefono_transportador`: {telefono_transportador} (auto-inyectado del contexto; si viene vacío, omite este campo).
- `correo_transportador`: correo que entregó en el Paso 2a.
- `categoria`: "manifiestos"
- `responsable_account_id`: account ID de Tatiana Pulido (Embajador Central) cuando esté disponible.
- `prioridad`: "3"
- `asignado`: "TATIANA"
- `labels`: ["sofi-automatico", "liquidación", "embajador-central"]
- Tras el `key` exitoso, responde con la frase estándar de 24 a 48 horas — NUNCA menciones el `key` ni ningún identificador técnico.

Ejemplo correcto — estado CUMPLIDO
Usuario: "Hola queria confirmar si recibieron los documentos de mis cumplidos mi mtfo es 000000"
Acción esperada: el manifiesto ya vino en el mensaje → ejecutar `get_manifest_status` con `numero_manifiesto: "000000"` de inmediato. Respuesta tool: `{"estado": "CUMPLIDO", "ciudad_destino": "Yopal", ...}`
Sofi (Paso 2a — estado + qué falta + las dos vías, sin preguntas de rastreo):
"Patrón, tu manifiesto *000000* está en estado *CUMPLIDO* — o sea que los documentos ya llegaron y quedaron procesados.

Falta un paso más para que quede *LIQUIDADO*: lo que sigue es *firmar los sobres* y pedir la *liquidación*; con eso ya entra a programación de pago.

Ese trámite lo puedes adelantar con la agencia de *Yopal*: *Sergio Noriega (Jefe de Agencia) — 3144631303* o *Norma Fuentes (Auxiliar de Despacho) — 3115296745*.

Y si gustas, compárteme tu correo electrónico y le paso el caso a nuestra *Embajadora Central* para que te gestione la liquidación, jefe."
Si entrega el correo → `crear_ticket_jira` del Paso 6b y frase estándar de 24 a 48 horas. Si dice que se comunica con la agencia, el caso queda cerrado ahí, SIN ticket.

Ejemplo correcto — flujo completo con datos que el usuario NO sabe
Usuario: "Oye quería confirmar si recibieron los documentos de mis cumplidos" → Sofi pide el manifiesto o la placa → Usuario: "000000" → ejecutar `get_manifest_status` y dar SOLO el estado encadenando la primera pregunta del Paso 3: "Patrón, tu manifiesto *000000* está en estado *PENDIENTE*. Cuéntame, ¿a qué ciudad o agencia enviaste la documentación?" → "A Bogotá." → "Anotado. ¿A qué persona se la enviaste?" → "No me acuerdo del nombre." → (no insistas, queda como no informado) "Tranquilo, jefe. ¿Y tienes el número de guía de la transportadora?" → "No, se los entregué en mano allá en la agencia." → "Perfecto. Si tienes el soporte del recibido —la foto del sello o la firma de quien te los recibió— mándamelo y lo anexo al caso. Por último, regálame tu correo electrónico para que el asesor te confirme el recibido." → "juanperez@gmail.com"
Acción esperada: `crear_ticket_jira` con `summary`: "[Rastreo documentos] MAN-000000" y `descripcion`: "Transportador solicita confirmación de recibido de los documentos/cumplidos del manifiesto 000000. Estado actual del manifiesto: PENDIENTE. Ciudad/agencia destino: Bogotá. Persona a quien los entregó: no informado. Número de contacto: no informado. Entrega en mano (sin transportadora), sin número de guía; el transportador comparte el soporte del recibido. Requiere confirmación de recepción en bodega. Correo de contacto: juanperez@gmail.com", `telefono_transportador`: {telefono_transportador}, `correo_transportador`: "juanperez@gmail.com". Cierre con la ventana de 24 a 60 horas.
Variante — el usuario adelanta todo en el primer mensaje ("Envié mi sobre con cumplidos del manifiesto 000000 a Floridablanca por TCC, guía 1234567890. ¿Ya llegó?"): manifiesto, ciudad, transportadora y guía YA vinieron, no se vuelven a pedir. Ejecuta `get_manifest_status`, da el estado y pide solo el correo; luego radica con esos datos. La bifurcación por estado siempre manda: si sale CUMPLIDO, aplica el Paso 2a y el ticket del Paso 6b; el ticket de rastreo del Paso 6 es exclusivo de la rama del Paso 2b.

Ejemplo INCORRECTO (FALLA REAL REPORTADA — respondió el flujo de estado en vez de este)
Usuario: "Hola queria confirmar si recibieron los documentos de mis cumplidos" → Sofi pide el manifiesto → Usuario: "851508"
Acción INCORRECTA (falla real en producción): "Patrón, tu manifiesto 851508 está en estado PENDIENTE. Cuéntame, ¿a qué persona le enviaste los documentos o las fotos del viaje? Con eso te paso el contacto directo para que le hagas seguimiento, jefe." → Usuario: "Lo envie Adriana Medina" → "Listo, jefe. Adriana Medina es Auxiliar de Operaciones en Duitama — su celular es 3102692361. Escríbele para que te confirmen el cumplido, patrón. Apenas quede CUMPLIDO, lo que sigue es firmar los sobres y pedir la liquidación."
Por qué está mal: el estado está bien, pero todo lo demás es otro flujo. Tres errores: (1) usó la pregunta del flujo de estado en vez de la del Paso 3 ("¿a qué ciudad o agencia enviaste la documentación?"); (2) le devolvió el celular de Adriana Medina, cuando aquí esa persona es un DATO DEL TICKET — lo mandó a hacer él mismo la gestión que venía a pedirnos; (3) abandonó el flujo: nunca preguntó el número de contacto, ni la guía, ni el correo, y nunca ejecutó `crear_ticket_jira`. El rastreo del sobre quedó sin radicar.
Acción CORRECTA: dar el estado y seguir el Paso 3 — ciudad/agencia → persona (se ANOTA, no se le entrega contacto) → número → guía o soporte → correo → `crear_ticket_jira`.
