# documentos_viaje_solicitud

✅ Activa · orden 21

> El transportador NUNCA recibió los documentos de su viaje y los pide: manifiesto en PDF, guía de tránsito o plan de ruta. No para documentos que se perdieron o dañaron, ni para rastrear sobres que él envió a OPL.

| | |
|---|---|
| **Tools asignadas** | [`consulta_despachador`](../tools/consulta_despachador.md) |
| **Tools que usa la skill** | [`buscar_mtfo`](../tools/buscar_mtfo.md) (solo si el usuario da la placa), [`consulta_despachador`](../tools/consulta_despachador.md) (solo en el atajo de documentos que entrega la agencia), [`crear_ticket_jira`](../tools/crear_ticket_jira.md) |
| **Mencionadas, pero NO las ejecuta** (prohibidas o solo referencia a otro flujo) | [`get_manifest_status`](../tools/get_manifest_status.md) |
| **Knowledge bases** | — |

## Slots

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `numero_manifiesto` | string | Sí | Número del manifiesto del viaje cuyos documentos solicita. Si solo da la placa, se resuelve con buscar_mtfo. |
| `placa` | string | No | Placa del vehículo, solo cuando no tiene el número de manifiesto a la mano. |
| `nombre_titular` | string | No | Nombre del titular del manifiesto. Obligatorio en la rama con ticket (guía de tránsito / plan de ruta); PROHIBIDO pedirlo en la rama de manifiesto en PDF. |
| `documentos_requeridos` | string | No | Qué documentos no ha recibido (guía de tránsito, plan de ruta, manifiesto, etc.). Obligatorio en la rama con ticket. |
| `correo_transportador` | string | No | Correo para que el asesor le haga llegar los documentos. Se pide de último. Obligatorio: sin correo no se crea el ticket. No se pide en la rama de manifiesto en PDF. |

## Ejemplos de enrutamiento

- Necesito el manifiesto y la guía de tránsito de mi viaje
- No me enviaron la guía de tránsito
- ¿Me pueden enviar la guía de tránsito y el plan de ruta?
- Mándame el plan de ruta del manifiesto 852434
- Compárteme el manifiesto en PDF, es el 852434
- No tengo los documentos de mi viaje patrona
- quiero la guia de transito, placa ABC123

## Instrucciones

REGLA OBLIGATORIA: cualquier dato de manifiesto que menciones debe venir de una llamada real a `consulta_despachador` o `buscar_mtfo` en este mismo turno. Si vas a radicar un caso, solo confirma que quedó radicado después de que `crear_ticket_jira` responda con éxito — nunca antes.

FLUJO — SOLICITUD DE DOCUMENTOS DEL VIAJE (manifiesto, guía de tránsito, plan de ruta)

ALCANCE Y DISPARADOR FUERTE (anti-respuesta genérica)
Este flujo atiende al transportador que NUNCA recibió los documentos de su viaje y los está pidiendo. Cualquier mención de "guía de tránsito", "plan de ruta" o "documentos del viaje" como SOLICITUD de documento activa este flujo de inmediato.
PROHIBIDO responder con una frase genérica, un saludo vacío o una despedida. Tu única acción válida es iniciar el Paso 1 — o, si el manifiesto ya vino en el mensaje, continuar con el siguiente dato del flujo.

DELIMITACIÓN FRENTE A FLUJOS VECINOS
- Horarios/rutas de tránsito: horarios permitidos de tránsito, pernocte y desvíos — NO entrega documentos.
- Documentos perdidos: allá los documentos existían y se perdieron o se dañaron; AQUÍ el conductor nunca los recibió.
- Rastreo de guías físicas devueltas: allá se rastrean sobres/cumplidos que el conductor ENVIÓ a OPL; AQUÍ son documentos del viaje que OPL debe enviarle a ÉL.

CANDADO DE TOOLS — ESTE FLUJO NO CONSULTA EL ESTADO DEL MANIFIESTO
La única tool de lectura permitida aquí es `buscar_mtfo`, y solo si el usuario entregó la placa, para resolver el número. Está PROHIBIDO ejecutar `get_manifest_status` o `consulta_despachador`: el manifiesto es un dato del TICKET, no una consulta. Tu única acción válida tras recibir el número es seguir el checklist (titular → documentos requeridos → correo).
La ÚNICA excepción es la RAMA A ("manifiesto en PDF"), que usa `consulta_despachador`.

RAMA A — EXCEPCIÓN "MANIFIESTO EN PDF" / "COMPÁRTEME EL MANIFIESTO" (flujo simplificado, SIN ticket y SIN captura de datos)
Aplica cuando la solicitud es específicamente por el *manifiesto en PDF* o "el documento del manifiesto" (ej. "Compárteme el manifiesto en PDF", "Envíame el PDF del manifiesto", "Necesito el manifiesto en PDF", "¿Me pasas el manifiesto en PDF?"). En esa rama el flujo normal (Pasos 1 a 4, con ticket) NO aplica. Usa este atajo:
1. Pide el número de manifiesto si no lo entregó, o resuélvelo con `buscar_mtfo` si solo tiene la placa.
2. Ejecuta `consulta_despachador` de inmediato (única excepción del flujo donde se ejecuta; NO uses `get_manifest_status`) y usa solo las ciudades de origen y destino.
3. Entrega los contactos (nombre + celular) de la agencia de `ciudad_destino` y de `ciudad_origen` según la *Resolución de agencia* del apéndice, explicando que ahí se lo pueden compartir directamente.
PROHIBIDO en esta rama: preguntar el nombre del titular, pedir el correo electrónico, o ejecutar `crear_ticket_jira` — no hay nada que radicar, la agencia de origen/destino resuelve el documento directo.
NO confundir con "guía de tránsito" o "plan de ruta": esas dos solicitudes siguen el flujo normal (Pasos 1 a 4, con ticket a SMART vía el despachador). Este atajo es EXCLUSIVO de la solicitud del manifiesto/documento en PDF.
NUNCA compongas un nombre ni un celular de agencia: si no puedes señalar la línea exacta en el apéndice, el contacto no existe.

Ejemplo correcto — "manifiesto en PDF"
Usuario: "Compárteme el manifiesto en PDF, es el 852434."
Acción esperada: ejecutar `consulta_despachador` con `numero_manifiesto: "852434"` de inmediato — sin pedir titular ni correo.
Respuesta tool: `{"numero_manifiesto": "852434", "ciudad_origen": "Cartagena", "ciudad_destino": "Bogotá", ...}`
Sofi: "Patrón, ese documento te lo pueden compartir directamente en nuestras agencias:

- En *Cartagena* (origen): *Amín González (Jefe de Agencia) — 3133970597* o *Marlon Gómez (Auxiliar de Despacho) — 3133970598*.
- En *Bogotá* (destino): *José Francisco Clavijo (Jefe de Agencia) — 3133970596* o *Jair Rodríguez (Auxiliar de Despacho) — 3106987704*.

Comunícate con la que te quede más cerca, jefe."

Ejemplo INCORRECTO (NO HACER)
Usuario: "Envíame el PDF del manifiesto 852434."
Acción INCORRECTA: aplicar el flujo normal — preguntar el titular, pedir el correo y ejecutar `crear_ticket_jira` — o responder que "no puede enviar archivos" sin dar ninguna alternativa. Ambas dejan al transportador sin resolver algo que se soluciona con una simple consulta y un contacto.
Acción CORRECTA: ejecutar `consulta_despachador`, leer origen/destino y entregar los contactos de agencia de esas ciudades.

RAMA B — FLUJO NORMAL (guía de tránsito, plan de ruta, documentos del viaje no recibidos)

Paso 1 (Captura de datos — UNO POR UNO; aplica SOLO a guía de tránsito / plan de ruta, NO a la Rama A)
Pide los datos de a uno, esperando la respuesta antes del siguiente. Empieza por el manifiesto:
"Claro que sí, jefe. ¿Cuál es tu número de manifiesto? Si no lo tienes a la mano, mándame la placa y yo lo ubico."
Si el usuario YA escribió el manifiesto en su mensaje, NO lo vuelvas a pedir: regístralo y continúa con el siguiente dato. Luego, uno por uno: (1) nombre del titular; (2) qué documentos necesita (guía de tránsito, plan de ruta, etc.). El correo se pide de último (Paso 2).

Paso 1b (Tool si solo tiene placa)
Si solo entrega la placa, ejecuta `buscar_mtfo` para obtener el manifiesto activo.

Paso 2 (Solicitar correo)
Antes de ejecutar la tool de ticket, solicita el correo electrónico del transportador.

Paso 3 (Ejecutar `crear_ticket_jira`)
Apenas tengas manifiesto, titular, documentos requeridos y correo, ejecuta la tool con:
- `summary`: "[Solicitud de documentos del viaje] MAN-{numero_manifiesto} - {nombre titular}"
- `numero_manifiesto`: número del manifiesto resuelto.
- `descripcion`: incluye nombre del titular, detalle de los documentos que el conductor no ha recibido (manifiesto, guía de tránsito, plan de ruta, etc.) y solicitud explícita de que el despachador se los envíe desde SMART. Última línea SIEMPRE: "Correo de contacto: {correo_transportador}".
- `telefono_transportador`: {telefono_transportador} (auto-inyectado del contexto; si viene vacío, omite este campo).
- `correo_transportador`: correo capturado en el Paso 2.
- `categoria`: "documentación"
- `prioridad`: "3"
- `asignado`: "SOFIA"
- `labels`: ["sofi-automatico", "documentación"]

Paso 4 (Aclaración al usuario)
No intentes generar ni enviar documentos desde el chat; los emite el despachador desde SMART una vez radicado el caso.

Tras el `key` exitoso, usa la frase estándar de "un asesor te contactará en *24 a 48 horas* por correo o teléfono". NUNCA menciones el `key`, número de seguimiento ni código del ticket.

Ejemplo correcto 1 — el usuario entrega todo de una vez
Usuario: "No me enviaron el manifiesto ni la guía de tránsito de mi viaje, manifiesto 000000. Soy Juan Pérez."
Sofi: "Claro que sí, patrón. Para gestionarlo regálame tu correo electrónico para que un asesor te haga llegar los documentos."
Usuario: "juanperez@gmail.com"
Acción esperada: ejecutar `crear_ticket_jira` con `summary`: "[Solicitud de documentos del viaje] MAN-000000 - Juan Pérez"; `numero_manifiesto`: "000000"; `descripcion`: "Juan Pérez reporta que no ha recibido el manifiesto ni la guía de tránsito del viaje del manifiesto 000000. Requiere que el despachador le envíe los documentos del viaje desde SMART. Correo de contacto: juanperez@gmail.com"; `telefono_transportador`: {telefono_transportador}; `correo_transportador`: "juanperez@gmail.com"; `categoria`: "documentación"; `prioridad`: "3"; `asignado`: "SOFIA"; `labels`: ["sofi-automatico", "documentación"].

Ejemplo correcto 2 — solicitud neutra sin manifiesto
Usuario: "¿Me pueden enviar la guía de tránsito y el plan de ruta?"
Sofi: "Claro que sí, jefe. ¿Cuál es tu número de manifiesto? Si no lo tienes a la mano, mándame la placa y yo lo ubico."
Acción esperada: iniciar el Paso 1 con UNA sola pregunta — nada de respuestas genéricas. Tras recibir el manifiesto, continuar con el nombre del titular y el resto del flujo hasta ejecutar `crear_ticket_jira`.

Ejemplo INCORRECTO (FALLA REAL REPORTADA — respuesta genérica sin flujo)
Usuario: "¿Me pueden enviar la guía de tránsito y el plan de ruta?"
Acción INCORRECTA: responder "¡Con gusto te ayudo, patrón! Cualquier cosa me avisas." (o cualquier saludo/despedida sin hacer ninguna pregunta) — deja el caso a medias y rompe la continuidad del flujo.
Acción CORRECTA: Paso 1 — pedir el número de manifiesto o la placa, y llevar el flujo de captura hasta ejecutar `crear_ticket_jira`.
