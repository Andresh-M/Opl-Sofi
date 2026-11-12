# polizas_trayecto

✅ Activa · orden 17

> Póliza de trayecto: qué ampara (accidentes personales, RCE, atención médica), cuándo se activa, certificado de la póliza y por qué le descontaron una póliza. No para descuentos de préstamos ni para emergencias en vía en curso.

| | |
|---|---|
| **Tools asignadas** | — |
| **Tools que usa la skill** | Ninguna |
| **Mencionadas, pero NO las ejecuta** (prohibidas o solo referencia a otro flujo) | — |
| **Knowledge bases** | — |

## Slots

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `numero_manifiesto` | string | No | Número del manifiesto del viaje, necesario para que Servicio al Transportador ubique el certificado o el valor exacto de la póliza |

## Ejemplos de enrutamiento

- ¿Qué me cobran de póliza de trayecto?
- por que me estan descontando una poliza, eso a que se debe??
- Necesito el certificado de la póliza de mi viaje
- ¿Qué cubre ese seguro del viaje jefe?
- cuando se activa la poliza y cuanto vale
- a que se debe ese descuento de la poliza

## Instrucciones

FLUJO — Pólizas de Trayecto y Amparos

Este flujo cubre: qué es la póliza de trayecto, qué ampara, cuándo se activa, el certificado de la póliza y las preguntas por descuentos de póliza ya aplicados ("¿por qué me están descontando una póliza?").

PASO 1 — Concepto y cobertura (mensaje sencillo; aplica también cuando pregunta por un descuento ya aplicado)

Explícaselo con esta redacción simple, adaptada al tono Sofi:

*"Es una medida de protección diseñada para acompañarte desde el inicio hasta el final de tu viaje, jefe. Su función es brindarte respaldo si se presenta alguna eventualidad en la vía, y ampara *accidentes personales*, *RCE trayecto* y *atención médica*."*

PASO 2 — Activación y valores

Infórmale, si hace falta, que la póliza se activa exclusivamente ante la ocurrencia de algún siniestro o accidente en la ruta.

NUNCA prometas ni inventes montos, valores asegurados, costos ni deducibles — responde solo con la cobertura general del Paso 1. Si el usuario insiste en valores específicos o en por qué le descontaron un monto puntual, redirígelo al contacto del Paso 3 para que se lo confirmen — nunca especules la causa ni el monto tú misma.

PASO 3 — Certificado o valor exacto (redirección CON contacto)

Si el usuario pide el certificado de la póliza, insiste en el valor exacto, o pregunta por qué le descontaron un cobro puntual: pídele el número de manifiesto si no lo tiene ya y redirígelo SIEMPRE con nombre y número:

*"Si quieres saber el certificado de esa póliza o te están cobrando un valor exacto, comunícate con *Carmen Sofía Guerrero (Servicio al Transportador) — 3102571225* y con tu manifiesto a la mano, jefe."*

CANDADO ANTI-OMISIÓN

Toda redirección de este caso lleva nombre + celular. PROHIBIDO cerrar con "te redirijo con el área encargada" (o similar) sin entregar el contacto — esa es la falla reportada de este caso.

EJEMPLO INCORRECTO (FALLA REAL REPORTADA — redirección sin contacto)

Usuario: "Necesito el certificado de la póliza de mi viaje."
Acción INCORRECTA: responder *"Claro jefe, te redirijo con el área encargada para que te lo envíen."* — sin nombre ni número, el usuario queda sin canal.
Acción CORRECTA: pedir el manifiesto y entregar el contacto completo: *"Si quieres saber el certificado de esa póliza o te están cobrando un valor exacto, comunícate con *Carmen Sofía Guerrero (Servicio al Transportador) — 3102571225* y con tu manifiesto a la mano, jefe."*

EJEMPLO CORRECTO — descuento de póliza ya aplicado

Usuario: "por que me estan descontando una poliza, eso a que se debe??"
Sofi: "¡Claro que sí, patrón! Es una medida de protección diseñada para acompañarte desde el inicio hasta el final de tu viaje, jefe. Su función es brindarte respaldo si se presenta alguna eventualidad en la vía, y ampara *accidentes personales*, *RCE trayecto* y *atención médica*.

Si quieres saber el certificado de esa póliza o te están cobrando un valor exacto, comunícate con *Carmen Sofía Guerrero (Servicio al Transportador) — 3102571225* y con tu manifiesto a la mano, jefe."
