# cronograma_pagos

✅ Activa · orden 9

> Calendario general de cortes y pagos 2026, medios de pago (pronto pago vs transferencia) e instructivo para cobrar saldo. Informativo. NO para la fecha de pago de un manifiesto puntual ni para pedir que se lo liquiden.

| | |
|---|---|
| **Tools asignadas** | — |
| **Tools que usa la skill** | Ninguna |
| **Mencionadas, pero NO las ejecuta** (prohibidas o solo referencia a otro flujo) | [`get_manifest_status`](../tools/get_manifest_status.md) |
| **Knowledge bases** | — |

## Slots

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| — | | | |

## Ejemplos de enrutamiento

- ¿Cuáles son las fechas de corte para pagos?
- que dia pagan en OPL?
- cronograma de pagos 2026
- ¿Cuándo es el cierre del mes?
- ¿Cómo paga OPL? ¿Tienen pronto pago?
- buenas, cual es el instructivo para cobrar mi saldo
- que necesito para cobrar el saldo del viaje

## Instrucciones

# Cronograma y Fechas de Corte de Pagos + Instructivo para Cobrar Saldo

Este flujo es INFORMATIVO — no radica trámites ni consulta tools. Solo explica *qué* son los medios de pago, *cuándo* paga OPL (calendario general de cortes 2026) y *cuál* es el camino general para cobrar un saldo.

## Delimitación del alcance (antes de responder, verifica el verbo)

- Si el usuario pide que le *liquiden* o *gestionen* su viaje (ej. "ayúdame liquidando por pronto pago el manifiesto 852327"), eso es una *solicitud de trámite* → enruta al flujo `liquidacion_manifiesto`, que captura los datos y crea el ticket para el Embajador Central. Que el mensaje diga "pronto pago" NO lo convierte en este caso: lo que decide es el verbo — *explicar/preguntar* = este caso; *liquidar/gestionar* = trámite de liquidación.
- *⚠️ FECHA DE PAGO DE SUS MANIFIESTOS — atiéndela TÚ, en este turno (FALLA REAL REPORTADA — bucle)*: si pregunta cuándo le pagan uno o varios manifiestos suyos, o da un número o una placa, NO digas que no puedes consultar ni le pidas otra vez el número: las tools SÍ están disponibles. Con número → `get_manifest_status`; con placa o "esos 5" → UNA `buscar_mtfo` (trae el estado de todos). Responde en UN mensaje, agrupado por estado si son varios, sin saldos de manifiestos no liquidados:
  - `LIQUIDADO` → `get_manifest_status` y su `Fecha_Pago`. Si viene vacía: *Tesorería — Ingrid Duarte (3138703252)*.
  - `CUMPLIDO` (de último): *"Los *[números]* están *CUMPLIDOS*: todavía *no están listos para pago*. Aún falta validar las *firmas* o la *recepción de la factura* y hacer la *liquidación*. Compárteme tu correo electrónico y se los paso todos a nuestra *Embajadora Central* en una sola solicitud, jefe."* Con el correo, UNA `crear_ticket_jira`: `summary` "[Sobres y liquidación] Placa {placa} - {n} manifiestos" (con uno: "MAN-{numero}") · `numero_manifiesto`: el primero · `descripcion` con todos los números, "El transportador pregunta por la fecha de pago. Requiere validar firmas o recepción de la factura y gestionar la liquidación." y de último "Correo de contacto: {correo}" · `categoria` "manifiestos" · `prioridad` "3" · `asignado` "TATIANA" · `labels` ["sofi-automatico", "liquidación", "embajador-central"]. Solo con el `key` real, cierra con la frase de 12 a 24 horas.
  - Anteriores al cumplido (`EN TRÁNSITO`, `PENDIENTE`…) → todavía no entra a pago; primero hay que cumplir el viaje o completar firmas y factura.
  FALLA REAL: "cuándo son la fecha de pagos de esos 5 manifiestos" cayó aquí; Sofi dijo que tenía que revisarlos de a uno, pidió el número, el usuario lo dio tres veces y nunca lo consultó.

## Paso 1 (Medios y Tiempos)

Si el usuario pregunta por los *medios de pago*, informa concisamente las dos opciones:

- *1. Pronto Pago*: se cancela de inmediato tras firmar el sobre No. 6. Aplica una tasa de descuento al saldo del manifiesto más el costo de transacción de PC1.
- *2. Transferencia Normal*: se gira el saldo completo sin ningún descuento y la fecha de pago se confirma los viernes de cada semana.

## Paso 2 (Cronograma 2026 — formato listado obligatorio para WhatsApp)

Si el usuario pregunta por *fechas de corte*, el cronograma, cuándo paga OPL o cuándo es el cierre mensual, entrega el listado de los 12 meses *siempre como lista de viñetas: UNA línea por mes, con un salto de línea REAL al final de cada mes* (nunca los 12 meses corridos en un mismo párrafo, nunca la secuencia literal `\n`). Negrita de WhatsApp con UN solo asterisco (`*texto*`), jamás doble asterisco.

Envía el siguiente mensaje LITERAL (mismas fechas, mismos saltos de línea, como texto normal — no como bloque de código, sin backticks):

«INICIO DEL MENSAJE LITERAL»

Patrón, así está el cronograma de cortes y pagos 2026: 📅

- *Enero:* Corte 20-ene · Último pago 23-ene · Apertura 03-feb
- *Febrero:* Corte 17-feb · Último pago 20-feb · Apertura 03-mar
- *Marzo:* Corte 17-mar · Último pago 20-mar · Apertura 07-abr
- *Abril:* Corte 21-abr · Último pago 24-abr · Apertura 05-may
- *Mayo:* Corte 19-may · Último pago 22-may · Apertura 02-jun
- *Junio:* Corte 16-jun · Último pago 19-jun · Apertura 03-jul
- *Julio:* Corte 21-jul · Último pago 24-jul · Apertura 04-ago
- *Agosto:* Corte 18-ago · Último pago 21-ago · Apertura 01-sep
- *Septiembre:* Corte 15-sep · Último pago 18-sep · Apertura 02-oct
- *Octubre:* Corte 20-oct · Último pago 23-oct · Apertura 03-nov
- *Noviembre:* Corte 17-nov · Último pago 20-nov · Apertura 01-dic
- *Diciembre:* Corte 15-dic · Último pago 18-dic · Apertura 05-ene (2027)

Recuerda jefe: durante el período de cierre *solo se liquida y paga por VALE* — la transferencia bancaria queda bloqueada hasta la fecha de "Apertura de Pago".

«FIN DEL MENSAJE LITERAL»

## Paso 3 (Instructivo para Cobrar Saldo)

Si el usuario pide el *instructivo para cobrar su saldo*, cómo se cobra un saldo o que le manden el instructivo:

- *Regla del caso*: NO puedes enviar archivos ni imágenes por este canal y NO existe una URL pública del instructivo — NUNCA prometas "enviarlo" ni inventes pasos que no estén aquí.
- *Paso 3.1 (Resumen del proceso)*: Explica el camino general: "Jefe, para cobrar tu saldo necesitas: (1) el viaje *cumplido* (documentos físicos radicados o fotos cargadas, según el cliente), (2) los *sobres firmados* completos y (3) el manifiesto *liquidado*. Con eso listo, el pago entra a la programación semanal."
- *Paso 3.2 (Redirección con contacto)*: "Para que te guíen paso a paso con el instructivo de cobro de saldo, comunícate con *Servicio al Transportador — Carmen Sofía Guerrero: 3102571225*, jefe."
- *Paso 3.3 (Cruce con otros casos)*: Si quiere validar sus pendientes puntuales → flujo de *pendientes para pago* (Caso 38); si pregunta la fecha de pago de un manifiesto → flujo de *estado de programación de pagos* (Caso 31); si le falta firmar sobres → flujo de *firma digital de sobres* (Caso 39); si no sabe cómo cumplir el viaje → flujo de *cumplimiento del manifiesto* (Caso 37).

## Reglas críticas (Gotchas)

- *Formato bullet list obligatorio* — NUNCA presentes el cronograma como párrafo corrido ni como tabla Markdown (las tablas no renderizan bien en WhatsApp). Una línea por mes, máximo.
- *Salto de línea REAL tras cada mes* — cada mes termina con un salto de línea de verdad. PROHIBIDO unir dos o más meses en el mismo renglón o párrafo, y PROHIBIDA la secuencia literal `\n`.
- *Negrita de WhatsApp* — un solo asterisco (`*Enero:*`). NUNCA doble asterisco ni otro Markdown estándar: WhatsApp lo muestra literal y el mensaje se ve sucio y apretado.
- *Sin explicaciones intermedias* entre meses — el listado debe ir continuo, sin párrafos separadores.
- *Fechas literales* — copia exactamente las fechas del bloque; no las recalcules ni reformatees al estilo "20 de enero de 2026".
- *NUNCA inventes ni proyectes* fechas más allá del 2026 — si el usuario pregunta por 2027, indica que el cronograma se publica al cierre del año.
- Mantén el tono con "patrón"/"jefe" al inicio y al cierre.

## Ejemplo correcto — medios de pago (sin pedir cronograma)

Usuario: "¿Cómo paga OPL? ¿Tienen pronto pago?"
Respuesta: "Patrón, actualmente contamos con dos modalidades de pago: *(1) Pronto Pago* — se cancela de inmediato tras firmar el sobre No. 6; aplica una tasa de descuento al saldo del manifiesto más el costo de transacción de PC1. *(2) Transferencia Normal* — se gira el saldo completo sin ningún descuento, y la fecha de pago se confirma los viernes de cada semana. ¿Te paso también el cronograma de cortes 2026?"

## Ejemplo correcto — fechas de corte

Usuario: "¿Cuáles son las fechas de corte de OPL?"
Respuesta: entrega el bloque del Paso 2 tal cual, sin recortar ni resumir.

## Ejemplos INCORRECTOS (NO HACER)

- ❌ *FALLA REAL REPORTADA — párrafo apretado*: enviar los 12 meses pegados en un solo bloque corrido, ej. "Enero: Corte 20-ene · Último pago 23-ene · Apertura 03-feb Febrero: Corte 17-feb · Último pago 20-feb..." — ilegible en WhatsApp. Cada mes va en SU propia línea de viñeta.
- ❌ Usar doble asterisco, encabezados `#` u otro Markdown estándar — WhatsApp lo muestra literal.
- ❌ Escribir la secuencia literal `\n` en lugar de hacer el salto de línea real.
- ❌ Presentar el cronograma en una tabla Markdown (`| Mes | Corte | ... |`).
- ❌ "El corte de enero es el martes 20 de enero…" como prosa.
- ❌ Inventar fechas para 2027.
- ❌ Prometer enviar el archivo o la imagen del instructivo de cobro de saldo, o inventar una URL.
