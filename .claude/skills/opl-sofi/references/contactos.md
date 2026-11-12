# Contactos, correos y URLs verificados

Fuentes que mandan, en este orden:

1. **Directorio de agencias del prompt**: [Prompt-Sofi.md](../../../../Prompt-Sofi.md), sección "Agencia más cercana por departamento" y las zonas siguientes, hasta "Contacto General OPL". Las skills del agente lo llaman *APÉNDICE — DIRECTORIO DE AGENCIAS POR CIUDAD* y aplican la *Resolución por cercanía* (zona → ciudad → departamento).
2. **Esta tabla**: contactos de áreas que no están en el prompt. Salen de las skills del agente vigentes al 2026-10-30.
3. El Excel (julio 2026) es la fuente más vieja. Si difiere de las anteriores, la versión vigente es la de las skills del agente.

Cuando respondas sobre un contacto, cita solo lo que está aquí o en el prompt. Si no existe, dilo. Nunca completes un número o un correo "plausible".

## Áreas (fuera del directorio de agencias)

| Área / rol | Nombre | Contacto | Usado en | Nota |
|---|---|---|---|---|
| Servicio al Transportador (general) | Carmen Sofía Guerrero | 3102571225 | varias | También en el prompt (Contacto General) |
| Área de Ajustes | Hamilton Hernández | 3142402843 | ajustes_pendientes, anticipo_descuento_valor_menor | Prompt + Excel coinciden |
| Gestor de Cumplido Digital (nacional) | Nelson García | 3123343356 | manifiesto_cumplimiento, estado_manifiesto, liquidacion_manifiesto | Solo rama DIGITAL |
| Embajador Central | Tatiana Pulido | 3102386192 | liquidación, valor a facturar, programación, pendientes | También Jefe de Agencia Duitama |
| Tesorería | Ingrid Duarte | 3138703252 | pagos_datos_bancarios, cronograma_pagos, estado_programacion_pagos | |
| Equipo de Contenedores | Yesmi Acosta | 3123290569 | contenedores_citas | Excel: "chicas de contenedores", mismo número |
| Dedicado Contenedores Buenaventura | Zully Vásquez / Flor Alba Ramírez | 3102168872 / 3163496725 | contenedores_citas | También en el prompt |
| Carga Internacional | William Jaimes (ingeniero) | 3008102950 | carga_internacional | Excel coincide |
| Flota Propia (alquiler/compra de equipos) | Juan Leonardo Solano (Inspector de Flota Propia) | 3224073722 | vehiculos_equipos | ⚠️ Excel dice 3123647391 |
| Mantenimiento (venta de equipos a OPL) | Byron Torres (Jefe de Mantenimiento) | 3102624744 | vehiculos_equipos | Excel coincide ("Bayron") |
| Refrigerados | Naren Felipe Esguerra (Coordinador Nacional de Refrigerados) | 3102567075 | oferta_carga_nacional | |
| Tráfico y Seguridad — Central de Monitoreo | Walter Enrique Jiménez | 3134998292 | vetos_sanciones, emergencias_via | Excel: responsable "Walter, equipo de tráfico" |
| Tráfico y Seguridad — Supervisor | Josimar Gutiérrez Noguera | 3204905869 | emergencias_via | |
| Jefe Nacional de Tráfico | Javier Enrique Amaya | 3123291086 | emergencias_via | |
| Apoyo en Ruta | Luis Felipe Dinger / Héctor Castro | 3144460064 / 3219575903 | emergencias_via, horarios_transito | |
| Policía de Carreteras | — | #767 | emergencias_via | |
| Jefatura de Operaciones | Yolanda Jiménez | 3214469937 | — | Solo aparece como ejemplo de **error** en facturacion_electronica_envio. No es canal activo de facturación |
| Servicio al Cliente | Jean Carlos Cháves / Diana Alejandra Ramírez | 3203926198 / 3102967352 | — | En el prompt |

### ⚠️ Contactos en conflicto

| Dato | Dónde | Conflicto |
|---|---|---|
| Cúcuta: William Miranda y Efraín Grimaldo con el **mismo** celular 3103480674 | Prompt-Sofi.md | Probable error de digitación en uno de los dos |
| Leonardo Solano | Excel 3123647391 vs. skill 3224073722 | Se conserva el de la skill |

## Correos

| Uso | Correo | Nota |
|---|---|---|
| Factura electrónica — OPL CARGA S.A.S | 900068426@factureinbox.co | Adjuntar ZIP con representación gráfica + XML |
| Factura electrónica — GHC TRANSPORTES S.A.S | 900009272@factureinbox.co | Ídem |
| Certificados de Ingresos / Referencia Comercial | certificacion.transportador@oplcarga.com | ⚠️ El Excel dice `certificaciontransportador@oplcarga.com.co` |
| PQR | pqr@oplcarga.com | |
| Port Cargo (descuentos/préstamos cuando el giro lo hizo Port Cargo) | solicitudesanticipos@portcargo.com.co | Solo en el Excel (fila 26). **Ninguna skill lo usa**: confirmar antes de incluirlo |

**Correos PROHIBIDOS** (ya alucinados en producción): `facturacion@oplcarga.com`, `cartera@oplcarga.com`.

**Contactos INVENTADOS por Sofi en producción** (no existen; nunca los uses): una supuesta "agencia de Malambo" con Andrés Montaño, Anyelith Manjarrez y Yasmin Hernández. Malambo es zona de Barranquilla.

## URLs

| Uso | URL | Nota |
|---|---|---|
| Certificados tributarios (autogestión) | https://www.oplcarga.com/#certificados__form | Excel coincide |
| Portal PQRS (Kawak) | https://www.kawak.com.co/oplcarga/pqrs/pqrs_index.php | ⚠️ El Excel dice `pqrs_form.php` |
| Sitio OPL | https://www.oplcarga.com/ | |
| Portal del Conductor (cumplido digital) | **PENDIENTE**, no validada por OPL | La rama DIGITAL usa el mensaje interino con Nelson García |

Las URLs de webhooks de n8n son internas: el prompt prohíbe revelarlas al usuario. Hoy `oferta_carga_nacional` incluye una dentro de sus instrucciones.

## Respuestas fijas del negocio (Excel + skills)

- **Contenedor vacío**: si va planillado como Consolidado, tiene 5 días calendario para devolverlo a puerto; si va como Expreso, 2 días calendario contados desde el descargue.
- **Ciclo ACH**: una transferencia hecha antes de las 3:00 p. m. aplica entre las 4:00 y las 6:00 p. m. del mismo día. Después de las 3:00 p. m., aplica al día siguiente. Un viernes después de las 3:00 p. m., aplica el siguiente día hábil.
- **Anticipo / sobre**: el sobre llega por correo o SMS. Tras firmarlo, la espera es de unos 30 minutos, o unas 2 horas si el transportador es nuevo.
- **Plazo para cumplir**: 1 a 2 días hábiles después del descargue. Si se incumple, hay multa y se retrasan la liquidación y el pago.
- **Medios de pago**: con *pronto pago*, el pago es inmediato al firmar el sobre No. 6, con un descuento de Port Cargo (PC1) del 3,5 % más el costo de la transacción. Con *transferencia normal*, el saldo completo se consigna de 8 a 15 días después de la liquidación. El Excel pide validar estos tiempos con Tesorería y Legal.
- **Póliza de trayecto**: cubre del origen al destino. Ampara accidentes personales, RCE de trayecto y atención médica por accidente. Se activa cuando ocurre un siniestro en la ruta.
- **Requisitos del certificado de ingresos / referencia comercial**: cédula del titular por ambas caras, tarjeta de propiedad por ambas caras, certificado de libertad y tradición si hay varios propietarios, contrato si el vehículo está en leasing, y a quién va dirigido.
