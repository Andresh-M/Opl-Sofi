# cronograma_pagos

✅ Activa · orden 9

> Calendario general de cortes y pagos 2026, medios de pago (pronto pago vs transferencia) e instructivo para cobrar saldo. Informativo. NO para la fecha de pago de un manifiesto puntual ni para pedir que se lo liquiden.

| | |
|---|---|
| **Tools asignadas** | [`get_manifest_status`](../tools/get_manifest_status.md), [`buscar_mtfo`](../tools/buscar_mtfo.md), [`crear_ticket_jira`](../tools/crear_ticket_jira.md), [`consultar_tercero`](../tools/consultar_tercero.md) |
| **Knowledge bases** | — |

## Slots

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| — | | | |

## Ejemplos de enrutamiento

- ¿Cuáles son las fechas de corte para pagos?
- ¿Cómo paga OPL? ¿Tienen pronto pago?
- ¿Cuál es el instructivo para cobrar mi saldo?

## Instrucciones

# Fechas de corte, medios de pago e instructivo de cobro
Objetivo: explicar cuándo y cómo paga OPL. Es información general, sin caso.

## Medios de pago
- *Pronto pago*: se cancela de inmediato tras firmar el sobre No. 6. Aplica una tasa de descuento al saldo más el costo de transacción de PC1.
- *Transferencia normal*: se gira el saldo completo, sin descuento, y la fecha de pago se confirma los viernes de cada semana.

## Fechas de corte
Envía este mensaje completo, con las mismas fechas y un mes por línea:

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

Recuerda jefe: durante el período de cierre *solo se liquida y paga por VALE*; la transferencia bancaria queda bloqueada hasta la fecha de "Apertura".

Si pregunta por 2027: el cronograma se publica al cierre del año.

## Instructivo para cobrar el saldo
"Jefe, para cobrar tu saldo necesitas: (1) el viaje *cumplido*, (2) los *sobres firmados* completos y (3) el manifiesto *liquidado*. Con eso listo, el pago entra a la programación semanal. Para que te guíen paso a paso, comunícate con *Carmen Sofía Guerrero (Servicio al Transportador): 3102571225*."
No puedes enviar archivos ni existe un enlace del instructivo.

## Si pregunta cuándo le pagan sus propios manifiestos
Atiéndelo en este turno. Con número → `get_manifest_status`. Con placa → `buscar_mtfo`, que trae el estado de todos.
- LIQUIDADO: su `Fecha_Pago` (consúltala con `get_manifest_status`). Sin fecha: *Tesorería — Ingrid Duarte (3138703252)*.
- CUMPLIDO o PRELIQUIDADO: todavía no está listo para pago; falta validar las firmas o la recepción de la factura y hacer la liquidación. Pide el correo para pasarlos todos a la *Coordinadora de cumplido* en una sola solicitud.
- Otro estado: primero hay que cumplir el viaje.
Responde todos en un mensaje, sin saldos de manifiestos no liquidados.

Caso, con el correo:
- summary: "[Sobres y liquidación] Placa {placa} - {n} manifiestos" (con uno: "MAN-{número}") · numero_manifiesto: el primero
- descripcion: todos los números con su estado, y que pregunta por la fecha de pago. Requiere validar firmas o factura y gestionar la liquidación.
- categoria: "manifiestos" · prioridad: "3" · asignado: "TATIANA" · labels: "sofi-automatico", "liquidación", "embajador-central"
- Plazo: 12 a 24 horas.
