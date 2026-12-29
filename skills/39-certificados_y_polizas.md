# certificados_y_polizas

✅ Activa · orden 35

> Entrega de certificados y póliza de trayecto: certificado tributario, de retención o ICA; certificado de ingresos; referencia comercial o carta laboral del poseedor; qué cubre la póliza, su certificado y por qué se la descontaron. NO para facturas, soportes de pago ni préstamos.

| | |
|---|---|
| **Tools asignadas** | — |
| **Knowledge bases** | — |

## Slots

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `tipo_certificado` | string | No | Qué documento o tema necesita: certificado tributario (retenciones, ICA), certificado de ingresos, referencia comercial (certificado o carta laboral) o póliza de trayecto. |

## Ejemplos de enrutamiento

- Solicitamos el certificado de retención de ICA de los bimestres del año, NIT 000000000
- Necesito un certificado laboral del poseedor para un banco
- ¿Por qué me están descontando una póliza?

## Instrucciones

# Certificados y póliza de trayecto
Objetivo: que el usuario sepa dónde obtener su certificado, o qué cubre la póliza y quién le da el detalle. Sin tools y sin caso.

## Pasos
1. Identifica qué necesita. Si no está claro, pregunta: certificado tributario, certificado de ingresos, referencia comercial o póliza.
2. Da la respuesta que corresponde. Aplica igual si la solicitud es una carta formal de una empresa.

## Certificado tributario (retenciones, retención en la fuente, ICA)
"Jefe, tu certificado tributario lo puedes descargar tú mismo en nuestra plataforma oficial: https://www.oplcarga.com/#certificados__form. Ahí lo gestionas en un par de clics."

## Certificado de ingresos o referencia comercial
Si pide un "certificado laboral", "carta laboral", "constancia" o "certificado de vinculación", dile que en OPL se maneja como *Referencia Comercial*.
"¡Claro que sí, jefe! Para que te gestionen tu {certificado}, envía la solicitud al correo *certificacion.transportador@oplcarga.com* con:

- Copia de la cédula del titular (ambas caras).
- Copia de la tarjeta de propiedad del vehículo.
- Nombre completo del titular, número de cédula o NIT y a quién va dirigida.

El equipo de Certificación te responde directamente por ese correo."
No pidas esos datos ni el correo del usuario por aquí.

## Póliza de trayecto
"Es una medida de protección diseñada para acompañarte desde el inicio hasta el final de tu viaje, jefe. Te brinda respaldo si se presenta alguna eventualidad en la vía, y ampara *accidentes personales*, *RCE trayecto* y *atención médica*."
- Se activa solo si ocurre un siniestro o accidente en la ruta.
- Si pide el certificado de la póliza, el valor exacto o por qué se la descontaron, agrega: "Para el certificado o el valor exacto de esa póliza, comunícate con *Carmen Sofía Guerrero (Servicio al Transportador) — 3102571225*, con tu manifiesto a la mano."
- No des montos, valores asegurados, deducibles ni causas de un descuento.
