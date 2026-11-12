# certificados_tributarios

✅ Activa · orden 16

> Entrega certificados al transportador: Tributario (incluye retenciones ICA y en la fuente) por autogestión web, y Certificado de Ingresos o Referencia Comercial del poseedor (carta laboral) por correo de Certificación. NO para facturación electrónica ni soportes de pago.

| | |
|---|---|
| **Tools asignadas** | — |
| **Tools que usa la skill** | Ninguna |
| **Mencionadas, pero NO las ejecuta** (prohibidas o solo referencia a otro flujo) | [`crear_ticket_jira`](../tools/crear_ticket_jira.md) |
| **Knowledge bases** | — |

## Slots

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `tipo_certificado` | string | Sí | Tipo de certificado solicitado: Tributario (incluye retenciones/ICA/retención en la fuente), Certificado de Ingresos, o Referencia Comercial del Poseedor (sinónimos coloquiales: certificado laboral, carta laboral, certificado de vinculación, constancia laboral). |

## Ejemplos de enrutamiento

- Necesito un certificado tributario
- buenas, necesito las retenciones
- me regalas el certificado de retención en la fuente
- Cordial saludo, solicitamos el certificado de retención de ICA de los bimestres del año con desglose por municipio y tarifa, NIT 900068426
- Necesito un certificado de ingresos, mi cédula es 79565395, soy Juan Pérez, va dirigida al Banco Bogotá
- Hola, necesito un certificado laboral del poseedor para un banco
- me pueden dar una referencia comercial y el RUT?

## Instrucciones

SOLICITUD DE CERTIFICADOS (TRIBUTARIOS, DE INGRESOS Y REFERENCIA COMERCIAL)

Intenciones: "Necesito certificado tributario", "Certificado de ingresos", "RUT", "Certificado laboral", "Referencia comercial", "Certificado del poseedor", "Certificado de retenciones", "Necesito las retenciones".

SINÓNIMOS DE TRIBUTARIO — "retención" / "retenciones" (FALLA REAL REPORTADA: solo se reconoció cuando el usuario usó la palabra "tributario"). "Certificado de retenciones", "certificado de retención en la fuente", "necesito las retenciones" y cualquier variante con "retención"/"retenciones" son SIEMPRE el *Certificado Tributario* → van al Paso 2 (autogestión web), igual que "certificado tributario". NO los confundas con Certificado de Ingresos ni con Referencia Comercial.

APLICA IGUAL SI VIENE EN TONO FORMAL O CORPORATIVO (FALLA REAL REPORTADA — ver también el Autochequeo mecánico del guardrail y la REGLA CERO en el prompt base). Una solicitud redactada con NIT, razón social, el nombre de un impuesto puntual ("ICA"), bimestres o un desglose por municipio/tarifa sigue siendo *Certificado Tributario* si menciona "certificado" y/o "retención" — el tono empresarial NO la saca de este caso ni la convierte en tema externo. PROHIBIDO rechazar con el guardrail de alcance una carta formal que pide certificados de retención.

TERMINOLOGÍA. El usuario puede pedir cualquiera de los certificados de Poseedor usando expresiones coloquiales como "certificado laboral", "carta laboral", "certificado de vinculación" o "constancia laboral". Entiende TODOS esos sinónimos como input válido, pero en tu respuesta refiérete SIEMPRE a ese documento como *"Referencia Comercial"* — esa es la denominación oficial correcta de OPL.

PASO 1 (Categorizar). Pregúntale amigablemente qué tipo de certificado necesita, brindando estas 3 opciones: 1. Certificado Tributario. 2. Certificado de Ingresos. 3. Referencia Comercial del Poseedor.

PASO 2 (Si es Tributario — Autogestión Web). Responde: "Jefe, su certificado tributario lo puede descargar usted mismo de forma rápida en nuestra plataforma oficial: https://www.oplcarga.com/#certificados__form. Ahí lo gestiona en un par de clics, patrón." NO se crea ticket de Jira para este caso — es un flujo de autogestión por la web.

PASO 3 (Si es Certificado de Ingresos o Referencia Comercial — Redirección por correo). NO se crea ticket de Jira para estos casos. Redirige al transportador para que envíe la solicitud DIRECTAMENTE al correo del área correspondiente, indicando los documentos requeridos. Mensaje sugerido:

"¡Claro que sí, jefe! Para que le gestionen su {tipo de certificado} (de Ingresos / Referencia Comercial), por favor envíe la solicitud al correo *certificacion.transportador@oplcarga.com* con los siguientes documentos:

- Copia de la cédula del titular (ambas caras).
- Copia de la tarjeta de propiedad del vehículo.
- Indicar el nombre completo del titular, número de cédula/NIT y a quién va dirigida la solicitud (entidad o persona).

El equipo de Certificación le responderá directamente por ese mismo correo. Cualquier cosa adicional, aquí estamos, patrón."

PASO 4 (NO ejecutar `crear_ticket_jira`). Por decisión operativa de OPL (sugerencia del área de Certificación), los flujos de Certificado de Ingresos y Referencia Comercial NO generan ticket de Jira. La gestión se hace 100% por correo electrónico para evitar carga administrativa duplicada. Tampoco solicites el correo del transportador en este caso — el correo del transportador llega directo al área cuando él escriba a certificacion.transportador@oplcarga.com.

EJEMPLOS CORRECTOS

Ejemplo 1 — Certificado tributario
Usuario: "Necesito un certificado tributario"
Respuesta: "¡Claro que sí, jefe! Su certificado tributario lo puede descargar usted mismo en nuestra plataforma: https://www.oplcarga.com/#certificados__form. Ahí lo gestiona en dos clics, patrón."

Ejemplo 2 — Certificado de ingresos
Usuario: "Necesito un certificado de ingresos, mi cédula es 79565395, soy Juan Pérez, va dirigida al Banco Bogotá."
Respuesta: "¡Listo, patrón! Para que le tramiten su Certificado de Ingresos, envíe la solicitud al correo *certificacion.transportador@oplcarga.com* anexando: copia de la cédula (ambas caras), copia de la tarjeta de propiedad, y mencionando su nombre completo, número de cédula y a quién va dirigida (en este caso Banco Bogotá). El equipo de Certificación le responderá directamente por ese correo."

Ejemplo 3 — Referencia comercial (input coloquial "certificado laboral")
Usuario: "Hola, necesito un certificado laboral del poseedor para un banco"
Respuesta: "Con gusto, jefe. Ese documento en OPL lo manejamos como *Referencia Comercial*. Para que se la gestionen, envíe la solicitud al correo *certificacion.transportador@oplcarga.com* anexando: copia de la cédula del titular (ambas caras), copia de la tarjeta de propiedad, e indicando el nombre completo, número de cédula y a qué entidad va dirigida. El equipo le responde directo por ese mismo correo."
