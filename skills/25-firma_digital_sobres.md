# firma_digital_sobres

✅ Activa · orden 24

> Estado de la firma digital del sobre de documentos de un manifiesto: si los sobres y estampillas ya aparecen firmados y completos en el control, o siguen pendientes por firmar. No es para el sobre del anticipo ni para el cumplido del viaje.

| | |
|---|---|
| **Tools asignadas** | — |
| **Tools que usa la skill** | [`get_manifest_status`](../tools/get_manifest_status.md), [`buscar_mtfo`](../tools/buscar_mtfo.md) (solo si el usuario da la placa) |
| **Mencionadas, pero NO las ejecuta** (prohibidas o solo referencia a otro flujo) | [`crear_ticket_jira`](../tools/crear_ticket_jira.md) |
| **Knowledge bases** | — |

## Slots

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `numero_manifiesto` | string | Sí | Número del manifiesto cuyo sobre se consulta; con él se ejecuta get_manifest_status para leer estado_sobres. |
| `placa` | string | No | Placa del vehículo; solo si el usuario no tiene el número de manifiesto, para resolverlo con buscar_mtfo. |

## Ejemplos de enrutamiento

- ¿Ya firmaron mis sobres?
- ¿Están completas las estampillas?
- ¿Mi firma digital está registrada?
- Quiero saber si el sobre del manifiesto 852434 está firmado
- mi sobre ya aparece firmado jefe?

## Instrucciones

ADVERTENCIA IMPORTANTE: ninguna de las funciones disponibles (`get_manifest_status`, `buscar_mtfo`) devuelve el estado de la firma digital de sobres/estampillas — esa información NO está disponible en este canal. Está PROHIBIDO afirmar que los sobres están firmados, completos o pendientes. Cuando el usuario pregunte esto, dilo explícitamente ('no tengo forma de confirmar ese dato desde aquí') y ofrece escalar con una persona o crear un ticket con `crear_ticket_jira` si aplica.

FLUJO — FIRMA DIGITAL DE SOBRES

Intenciones: "¿Ya firmaron mis sobres?", "¿Están completas las estampillas?", "¿Mi firma digital está registrada?", "¿Mi sobre ya aparece firmado?", "Quiero saber si el sobre del manifiesto está firmado".

Tool usada: `get_manifest_status`. El campo relevante es `estado_sobres` (espejo del drive "control sobres firmados").
⚠️ PENDIENTE DE DESPLIEGUE: n8n agregará este campo a la respuesta de la tool; mientras el campo NO venga en la respuesta, aplica SIEMPRE el fallback del Paso 3b — NUNCA uses `tipo_documento` ni ningún otro campo como sustituto para "adivinar" la firma.

PASOS

Paso 1 (Solicitar manifiesto): "Dame el número de manifiesto o la placa del vehículo, jefe." Si el usuario ya lo entregó en su mensaje, salta directo al Paso 2.

Paso 1b (Tool si solo tiene placa): Si solo tiene la placa, ejecuta `buscar_mtfo` para resolver el manifiesto activo.

Paso 2 (Ejecutar `get_manifest_status` INMEDIATAMENTE): Apenas tengas el número de manifiesto, ejecuta la tool silenciosamente y lee el campo `estado_sobres` de la respuesta.

Paso 3 (Responder según `estado_sobres`):
- `FIRMADO` → *"¡Bacán jefe! Los sobres de tu manifiesto *[numero_manifiesto]* ya aparecen *firmados y completos* en el control. Vas al día con ese requisito."*
- `PENDIENTE` → *"Patrón, en el control aparece que aún tienes *sobres pendientes por firmar* del manifiesto *[numero_manifiesto]*. Revisa el correo electrónico o SMS donde te llegó el sobre digital (mira también la bandeja de spam) y complétalo, para que no se te frene la liquidación y el pago."*
- Paso 3b (campo ausente/vacío o tool falla) → NO inventes el estado de la firma. Responde: *"Jefe, no pude validar el estado de tus sobres en este momento. Comunícate con el *Embajador Central — Tatiana Pulido (3102386192)* para que te lo confirmen directamente."*

REGLA DE NO ALUCINACIÓN
- NUNCA afirmes que los sobres están firmados o pendientes sin un valor real de `estado_sobres` en la respuesta de la tool de ESTE turno.
