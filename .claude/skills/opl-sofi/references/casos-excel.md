# Casos del Excel — lluvia de ideas de preguntas

Generado por `scripts/extract_excel_cases.py` desde el Excel del proyecto. No lo edites a mano: cambia el Excel o el mapeo del script y regenéralo.

El Excel es de julio de 2026 y es el **mapa de casos que el agente debe cubrir** y la intención original del negocio. Cuando contradice una skill actual del agente, la skill es la versión vigente (es más reciente). Los teléfonos y correos del Excel pueden estar desactualizados: compáralos con references/contactos.md.

## Índice

| Fila | Tema | Pregunta (resumen) | Skill |
|---|---|---|---|
| 2 | AJUSTE | Tengo pendiente un ajuste, quiero confirmar si el ajuste pendiente fue realizado, o tengo … | `ajustes_pendientes` |
| 3 | ANTICIPO | Cuando fue cancelado el anticipo del manifiesto? | `anticipo_fecha_soporte_ach` |
| 4 | ANTICIPO | No me ha llegado el anticipo a mi cuenta | `anticipo_no_recibido` |
| 5 | ANTICIPO | Por que recibi un anticipo por un valor menor al descrito en el manifiesto | `anticipo_descuento_valor_menor` |
| 6 | AJUSTE | Quiero mas anticipo?, o quiero un sobre anticipo? | `sobre_anticipo` |
| 7 | CERTIFICADO | Necesito los certificados tributarios, certificado de ingreso, certificado laboral del pos… | `certificados_tributarios` |
| 8 | CITAS | Cuantos dias tengo para devolver el contenedor vacio | `contenedores_citas` |
| 9 | CITAS | Necesito una cita para un descargue, devolución, entrega de la unidad vacia o contenedor e… | `contenedores_citas` |
| 10 | CUMPLIDOS/MANIFIESTOS | Puedo cumplir con fotos o debo entregar cumplidos fisicos?. En donde puedo cumplir? que of… | `manifiesto_cumplimiento` |
| 11 | CUMPLIDOS/MANIFIESTOS | En que estado se encuentra el manifiesto, mi viaje ya esta cumplido? | `estado_manifiesto` |
| 12 | TEMAS VARIOS | necesito el manifiesto de mi viaje, no tengo documentos, Quien me envia la guia de transit… | `documentos_viaje_solicitud` |
| 13 | CUMPLIDOS/MANIFIESTOS | Que tiempo tengo para cumplir un viaje? ¿me multarian si no cumplo con el tiempo estableci… | `manifiesto_cumplimiento` |
| 14 | CUMPLIDOS/MANIFIESTOS | Queria confirmar si recibieron los cumplidos o documentos?, me das razon de los documentos… | `guias_devueltas_recepcion` |
| 15 | CUMPLIDOS/MANIFIESTOS | se me perdieron los papeles, soportes de cumplidos del viaje, que hago? | `documentos_perdidos` |
| 16 | FACTURA ELECTRONICA | Como puedo verificar si mi factura electronica fue aceptada, rechazada o se encuentra pend… | `estado_factura_electronica` |
| 17 | FACTURA ELECTRONICA | Cual es el correo para el envio de la factura electronica | `facturacion_electronica_envio` |
| 18 | FACTURA ELECTRONICA | Elabore la factura del viaje y ahora tengo un ajuste, necesito que me confirmes que puedo … | `facturacion_electronica_envio` |
| 19 | FIRMA DIGITAL | Cómo puedo validar si todas los sobres o estampillas fueron firmados. Como puedo saber si … | `firma_digital_sobres` |
| 20 | OFERTA DE CARGA | Donde o con quien puedo enturnarme ya me encuentro disponible, Que viajes hay, Quiero carg… | `oferta_carga_nacional` |
| 21 | OFERTA DE CARGA | Que tipo de carga es, y como de ser el tipo de trailer y que accesorios o elementos para e… | `oferta_carga_nacional` |
| 22 | OFERTA DE CARGA | Y que valor tiene el viaje | `oferta_carga_nacional` |
| 23 | PAGOS | Cual es el valor a facturar del manifiesto?. | `valor_facturar_manifiesto` |
| 24 | PAGOS | Cual es la fecha de corte para los pagos | `cronograma_pagos` |
| 25 | PAGOS | Los manifiestos se encuentran programados?, Cual es la fecha estimada del pago de los mani… | `estado_programacion_pagos` |
| 26 | PAGOS | Cuales fueron los descuentos y/o prestamos aplicados en el pago y que manifiestos fueron c… | `pagos_descuentos_prestamos` |
| 27 | PAGOS | Cuales son los medios de pagos?, hay algun descuento? y cual es el tiempo de pago? | `cronograma_pagos` |
| 28 | PAGOS | Que tengo pendiente por pago?, por que no me han cancelado. | `pendientes_pago` |
| 29 | PAGOS | Necesito las liquidaciones y el soporte de pago | `pagos_descuentos_prestamos` |
| 30 | PAGOS | Necesito actualizar mis datos bancarios | `pagos_datos_bancarios` |
| 31 | PAGOS | Necesito un estado de cuenta o estado de cartera / Quiero saber lo que me han pagado desde… | `pagos_descuentos_prestamos` |
| 32 | POLIZAS DE TRAYECTO | Cual es el concepto de la poliza, que cubre y cuando se activa? | `polizas_trayecto` |
| 33 | QUEJAS PQR | Quiero informar sobre una QUEJA, RECLAMO, PETICIÓN, situación ocurrida con OPL | `pqr_quejas` |
| 34 | TEMAS VARIOS | alquileres y/o compra de vanes, furgones, traileres, tanques, camabaja, carroseria, mula, … | `vehiculos_equipos` |
| 35 | TEMAS VARIOS | Quiero saber acerca de viajes disponibles en carga internacional, que tipo de carga, la ru… | `carga_internacional` |
| 36 | TRAFICO Y TRANSITO | Cuál es el horario establecido para tránsito?, Hasta que horas puedo transitar?, Donde pue… | `horarios_transito` |
| 37 | TRAFICO Y TRANSITO | Me podrias informar acerca de la direccion actualizada del cargue, descargue | `direccion_cargue_descargue` |
| 38 | TRAFICO Y TRANSITO | ¿porque la placa y el conductor esta vetada? | `vetos_sanciones` |
| 39 | CITAS | Necesito una citas de retiro de contenedores (llenos o vacio) | `contenedores_citas` |
| 40 | CITAS | Hay algun costo por citas anuladas o incumplidas | `contenedores_citas` |
| 41 | ANTICIPO | Cuanto tiempo demora el ciclo ach (otros bancos). Por que aún no se refleja la consignació… | `anticipo_fecha_soporte_ach` |
| 42 | TEMAS VARIOS | ventas de vanes, furgones, traileres, tanques, camabaja, carroseria | `vehiculos_equipos` |
| 43 | TEMAS VARIOS | No conozco el número de manifiesto, no tengo el número de manifiesto | `consultar_numero_manifiesto` |
| 44 | TEMAS VARIOS | No se como cobrar mi saldo? | `cronograma_pagos` |
| 45 | ANTICIPO | Necesito el soporte de pago del anticipo | `anticipo_fecha_soporte_ach` |
| 46 | PAGOS | Ya emiti la factura y no me han cancelado. Necesito liquidar el manifiesto y con quien lo … | `liquidacion_manifiesto` |
| 47 | TEMAS VARIOS | Que hacer en caso que me quede varado?, Que hacer en caso de hurto o saqueo de la mercanci… | `emergencias_via` |

## Detalle por caso

### Fila 2 → `ajustes_pendientes`

**Pregunta:** Tengo pendiente un ajuste, quiero confirmar si el ajuste pendiente fue realizado, o tengo un ajuste por stand by, por cargue, por descargue, por negociacion con cliente, diferencia de peso, por alistamiento, por ajuste al flete y nadie me da respuesta o tengo un ajuste negativo

- **Tema:** AJUSTE
- **Quién pregunta:** CONDUCTOR Y POSEEDOR
- **Acción de la IA:** BUSCAR EN DRIVE DE AJUSTES
- **Funcionario OPL:** HAMILTON
- **Flujo e historia:** La IA debe preguntará al solicitante por el número de manifiesto (obligatoriamente o sino no lo tiene se redirige al numero del area de ajustes), y alli la IA valida si esta hecho o no, o sino aparece en el drive. Sino aparece en el Drive responde que esa solicitud aun no ha sido recibida por el despachador o comercial, en caso que si aparezca en el drive y este tenga valor y fecha, la IA responde que Si el valor de del ajuste, la fecha de ejecucion de este y el motivo de este, en caso que Si aparezca pero no tenga aun valor o fecha la IA responde que su ajuste esta en lista de tareas y sera gestionado en las proximas 48 horas. Por ultimo la IA consulta si quiere informacion adicional para redirigir al Area de Ajustes.
- **Observaciones:** Solucion Temporal: si el conductor no tiene el manifiesto, solictar nombre de agencia y informar los datos de contacto. Número de redireccion: 3142402843 Opcion ideal para obtener manifiesto, (requiere automatizacion): Localizar el numero de maniesto aa prtir de la placa del vehicuo y consultado los pedidos/viajes pendientes.
- **Preguntas al desarrollador:** La IA deberia hacer el seguimiento y notificar. Es posible?
- **Archivo fuente:** Drive ajuste
- **Tipo de respuesta:** Automatizacion
- **Criticidad:** BAJA
- **Estado de revisión:** ok

### Fila 3 → `anticipo_fecha_soporte_ach`

**Pregunta:** Cuando fue cancelado el anticipo del manifiesto?

- **Tema:** ANTICIPO
- **Quién pregunta:** POSEEDOR
- **Acción de la IA:** REEDIRECCION DE LA ACCION A UN WATHSAPP
- **Funcionario OPL:** SOFIA Y HAMILTON
- **Flujo e historia:** La IA preguntará el número de manifiesto al titular. y se redirige la solicitud al área de portcargo.
- **Observaciones:** Consultar a sistemas si podemos conectar la IA con el album digital en monitor
- **Preguntas al desarrollador:** Información clave de la persona que escribe
- **Interacciones:** 3 INTERACCIONES
- **Sugerencia:** ticket Jira
- **Tipo de respuesta:** Ticket en Jira
- **Criticidad:** MEDIA
- **Estado de revisión:** modificado

### Fila 4 → `anticipo_no_recibido`

**Pregunta:** No me ha llegado el anticipo a mi cuenta

- **Tema:** ANTICIPO
- **Quién pregunta:** CONDUCTOR Y POSEEDOR
- **Acción de la IA:** REEDIRECCION DE LA ACCION A SOFIA
- **Funcionario OPL:** SOFIA Y HAMILTON
- **Flujo e historia:** La IA le pregunta al Conductor Si ya firmo el sobre del Anticipo, Si la respuesta es SI entonces REEDIRIGA A PC1 ANTICIPOS, si la respuesta es NO entonces pregunte en que Agencia le dio el viaje y de alli le da el Directorio de esa Agencia, en caso que No contesten de debe reedirigir a SOFI
- **Observaciones:** El sobre les llega a su correo o SMS confrirma si llegaste y firmaste el sobre, tiempo de espera de 30 min si eres nuevo demora aproximadamente 2h para proceder el pago. NOTA: Ampliar información, documento, imagen, instructivo.
- **Preguntas al desarrollador:** Que pasa si no hay una respuesta por parte del equipo? hay una posibilidad de devolución.
- **Interacciones:** 3 INTERACCIONES
- **Sugerencia:** ticket Jira
- **Tipo de respuesta:** Ticket en Jira
- **Estado de revisión:** modificado

### Fila 5 → `anticipo_descuento_valor_menor`

**Pregunta:** Por que recibi un anticipo por un valor menor al descrito en el manifiesto

- **Tema:** ANTICIPO
- **Quién pregunta:** CONDUCTOR Y POSEEDOR
- **Acción de la IA:** REEDIRECCION DE LA ACCION A UN WATHSAPP
- **Funcionario OPL:** SOFIA Y HAMILTON
- **Flujo e historia:** Redireccionar a Port Cargo1 (Aliado estrategico). Dado que la tabla tiene reglas.
- **Observaciones:** PC1 Empresa externa, para generar anticipos. Port Cargo. Mucha gracias por tu solicitud, sin embargo, no podemos darte respuesta ya que las tasas y valores son manejados por nuestro aliado Port Cargo. Comunicate con nuestro aliado a este número xxx-xxx-xxxx. NOTA: Pendiente de redirección a quien se hará.
- **Sugerencia:** ticket Jira
- **Tipo de respuesta:** Ticket en Jira
- **Estado de revisión:** Modificado

### Fila 6 → `sobre_anticipo`

**Pregunta:** Quiero mas anticipo?, o quiero un sobre anticipo?

- **Tema:** AJUSTE
- **Quién pregunta:** CONDUCTOR
- **Acción de la IA:** REEDIRECCION DE LA ACCION A UN WATHSAPP
- **Funcionario OPL:** SOFIA Y HAMILTON
- **Flujo e historia:** La IA preguntará el número de manifiesto y se redirige al whatsapp del despachador. (Enviar directorio OPL)
- **Observaciones:** Pendiente de obtener el despachador, origen a partir del manifiesto. y así obtener la agencia que despacha para porveer númeor NOTA: Se hara una busqueda a partir del manifiesto para obtener el despachador para redirigir al despachador. Mensaje parecido al anterior. Nota; Seria ideal bajar el listado de las agencias y contactos a un excel. PAra elejcutar el flujo de recibir el manifiesto, utilizarlo para encontrara cual es el despachador y luego buscar segun el despachador la agencia y mostrar los datos de contacto.
- **Interacciones:** 2 a 3 interacciones
- **Archivo fuente:** DATA SMARTCARGO/ DIRECTORIO OPL CARGA
- **Tipo de respuesta:** Redireccion

### Fila 7 → `certificados_tributarios`

**Pregunta:** Necesito los certificados tributarios, certificado de ingreso, certificado laboral del poseedor

- **Tema:** CERTIFICADO
- **Quién pregunta:** POSEEDOR
- **Acción de la IA:** REEDIRECIONAR PAGINA WEB OPL O REEDIRECCIONAR AL ÁREA ENCARGADA
- **Funcionario OPL:** SOFIA Y HAMILTON
- **Flujo e historia:** La IA le desplegara un menu de opciones al solicitante para que puedan elegir el certificado que necesita, En caso elegir certificados tributarios la IA enviara el link de la pagina web de OPL ( https://www.oplcarga.com/#certificados__form ). En caso que requiera el certificado de ingreso y/o laboral del poseedor, la IA enviara el correo certificaciontransportador@oplcarga.com.co y le indicara cuales son los requisitos necesarios para que el área de impuesto pueda emitir el certificado solicitado. (Copia Cédula de ciudadanía por dos caras, Copia tarjeta Propiedad dos caras, si el vehículo posee más de un propietario adjuntar certificado de libertad y tradición, si el vehículo se encuentra en leasing adjuntar contrato de locatario, y finalmente a quien debe ir dirigida la solicitud).
- **Observaciones:** Respondido totalmente por IA inicialmente
- **Sugerencia:** Tener en cuenta el flujo e historial del proceso. Educar al transportador con la palabra referencia comercial o de vinculación
- **Tipo de respuesta:** Automatica
- **Estado de revisión:** modificada

### Fila 8 → `contenedores_citas`

**Pregunta:** Cuantos dias tengo para devolver el contenedor vacio

- **Tema:** CITAS
- **Quién pregunta:** CONDUCTOR
- **Acción de la IA:** DAR UNA RESPUESTA FIJA EN ARCHIVO DE PREGUNTAS Y RESPUESTAS A CREAR
- **Funcionario OPL:** SOFIA Y HAMILTON
- **Flujo e historia:** La IA informara que si el contenedor vacio va planillado como consolidado, tiene 5 días calendario para devolver a puerto, Si la unidad va planillado como expreso, tiene 2 días calendario para devolver el contenedor a puerto contando desde el día de descargue.
- **Observaciones:** Respondido totalmente por IA.
- **Preguntas al desarrollador:** Cuando son preguntas fijas como seria el formato a usar? Jpg, excel, pdf, word. En caso de directorio que formato necesitan.
- **Interacciones:** 1 interacción
- **Tipo de respuesta:** Automatica
- **Estado de revisión:** ok

### Fila 9 → `contenedores_citas`

**Pregunta:** Necesito una cita para un descargue, devolución, entrega de la unidad vacia o contenedor en Patios Colombia, simaritima, patio tocancipa maersk y intermodal (navemar)

- **Tema:** CITAS
- **Quién pregunta:** CONDUCTOR
- **Acción de la IA:** REEDIRECCION DE LA ACCION A UN WATHSAPP
- **Funcionario OPL:** SOFIA Y HAMILTON
- **Flujo e historia:** La IA solicitara el origen y destino de la unidad vacia, el comodato, la placa, el número de cédula del conductor, fecha y hora de la cita requerida. En caso que sea para las ciudades de bogota, medellin y yumbo se redirreciona la solicitud al equipo de contenedores y este le informara al conductor via whatsapp la cita asignada. En caso de que el destino sean las ciudades de barranquilla, cartagena y buenaventura la solicitud se redirige al agencista correspondiente. (Directorio OPL )
- **Observaciones:** Solicitamos el destino únicamente Número de chicas de contenedores: 3123290569. Contacto para destinos de Barranquilla: BERNARDO VANGRIEKEN, Buenaventura: ZULLY VAQUEZ, FLOR RAMIREZ. Cartagena: AMIN GONZALES, MARLON GOMEZ, RAMON PEREIRA.
- **Preguntas al desarrollador:** En caso que no sea necesario solicitar información, es posible confirmar datos?
- **Interacciones:** 3 interacciones
- **Archivo fuente:** DATA SMARTCARGO/ DIRECTORIO OPL CARGA
- **Tipo de respuesta:** Redireccion
- **Estado de revisión:** modificada

### Fila 10 → `manifiesto_cumplimiento`

**Pregunta:** Puedo cumplir con fotos o debo entregar cumplidos fisicos?. En donde puedo cumplir? que oficina OPL me queda mas cercana para cumplir?

- **Tema:** CUMPLIDOS/MANIFIESTOS
- **Quién pregunta:** CONDUCTOR Y POSEEDOR
- **Acción de la IA:** DATA SMARTCARGO
- **Funcionario OPL:** EQUIPO
- **Flujo e historia:** La IA ya conociendo el número de manifiestos, buscara en la datacore de erika el tipo de cumplido que se necesita, esto es dependiendo al cliente. En caso que la respuesta sea Digital, la IA le enviara el link del portal conductor para que pueda seguir los pasos y cargar las fotos correctamente.En caso que la IA responda que se debe cumplir con fisicos le enviara una imagen indicando las agencias donde se puede cumplir. Cuando pregunten en que donde cumplir, se le enviara el directorio de agencias.
- **Observaciones:** Link portal conductor, instructivo de como usar el portal. Lina, loraine, erick. Importante hablar con la ing, erika. Si se cumple fisico o digital estara en docuemnto y sera apartir del manifiesto.
- **Preguntas al desarrollador:** Sr. transportador la mayoria de los viajes pueden ser cumplidos con fotos claras, te gustaria saber si tu viaje lo puedes cumplir con fotos o fisicos?. En caso que responda si. Le enviara el flujo anterior.
- **Archivo fuente:** DATA SMARTCARGO

### Fila 11 → `estado_manifiesto`

**Pregunta:** En que estado se encuentra el manifiesto, mi viaje ya esta cumplido?

- **Tema:** CUMPLIDOS/MANIFIESTOS
- **Quién pregunta:** CONDUCTOR Y POSEEDOR
- **Acción de la IA:** DATA SMARTCARGO
- **Funcionario OPL:** EQUIPO
- **Flujo e historia:** Conociendo el número de manifiesto, la IA buscará en la datasmart cargo en que estado se encuentra. En caso que se encuentre CUMPLIDO, se le reenviara el contacto del embjador de origen y destino para gestionar la liquidación. En caso que se encuentre en estado EN TRANSITO, PENDIENTE se le reenviara el directorio de origen y destino para que pueda realizar el cumplido y la liquidación del manifiesto.
- **Sugerencia:** Brindar celular de los embajadores de origen y destino.
- **Archivo fuente:** DATA SMARTCARGO/ Directorio embajadores
- **Estado de revisión:** modificado

### Fila 12 → `documentos_viaje_solicitud`

**Pregunta:** necesito el manifiesto de mi viaje, no tengo documentos, Quien me envia la guia de transito y Plan de ruta?

- **Tema:** TEMAS VARIOS
- **Quién pregunta:** CONDUCTOR Y POSEEDOR
- **Acción de la IA:** REEDIRECCION DE LA ACCION A UN WATHSAPP
- **Funcionario OPL:** SOFIA Y HAMILTON
- **Flujo e historia:** la AI le preguntara por el número de manifiesto, se redirige la solicitud al despachador (Enviar directorio de OPL)
- **Observaciones:** Es posible que el área de trafico reenvie estos documentos dado a su disponibilidad? Objetivo de manifiesto, es identificar el despachador para poder enviar la información de dicho despachador y direccionarlo a dicho despachador. Si no tiene manifiesto solicita la placa, manifiesto de esa placa en transito. Listados de 5 en 5.
- **Archivo fuente:** DATA SMARTCARGO
- **Estado de revisión:** ok

### Fila 13 → `manifiesto_cumplimiento`

**Pregunta:** Que tiempo tengo para cumplir un viaje? ¿me multarian si no cumplo con el tiempo establecido ?

- **Tema:** CUMPLIDOS/MANIFIESTOS
- **Quién pregunta:** CONDUCTOR
- **Acción de la IA:** DAR UNA RESPUESTA FIJA EN ARCHIVO DE PREGUNTAS Y RESPUESTAS A CREAR
- **Funcionario OPL:** EQUIPO
- **Flujo e historia:** La IA respondera: Valoramos su puntualidad. Le recordamos que el plazo para reportar su entrega es de 1 a 2 días hábiles posteriores al descargue. Cumplir con este tiempo es esencial para evitar sanciones económicas. De lo contrario, se estará notificando el trámite de la multa correspondiente, lo cual podría retrasar su proceso de liquidación y de pago.
- **Tipo de respuesta:** Automatica
- **Estado de revisión:** ok

### Fila 14 → `guias_devueltas_recepcion`

**Pregunta:** Queria confirmar si recibieron los cumplidos o documentos?, me das razon de los documentos, papeles, soportes, cumplidos enviados?

- **Tema:** CUMPLIDOS/MANIFIESTOS
- **Quién pregunta:** CONDUCTOR Y POSEEDOR
- **Acción de la IA:** REEDIRECCION DE LA ACCION A UN WATHSAPP
- **Funcionario OPL:** EQUIPO
- **Flujo e historia:** La IA preguntará el número de manifiesto, a que ciudad envio la documentación, solicitar el número de guia. En caso que haya sido entregada personalmente compartir el soporte de cumplido. Luego, la IA le enviara el directorio de OPL.
- **Observaciones:** Redirigir al número del despachador o ciudad, teniendo en cuenta la ciudad o el manifiesto. Redirigir al embajador central
- **Sugerencia:** embajador central- tarea jira
- **Archivo fuente:** DATA SMARTCARGO / Directorio de Embajadores
- **Tipo de respuesta:** Ticket en Jira
- **Estado de revisión:** modificado

### Fila 15 → `documentos_perdidos`

**Pregunta:** se me perdieron los papeles, soportes de cumplidos del viaje, que hago?

- **Tema:** CUMPLIDOS/MANIFIESTOS
- **Quién pregunta:** CONDUCTOR Y POSEEDOR
- **Acción de la IA:** REEDIRECCION DE LA ACCION A UN WATHSAPP
- **Funcionario OPL:** EQUIPO
- **Flujo e historia:** La IA preguntará el número de manifiesto y la IA lo remitira con el despachador para que le den una pronta solucion.
- **Observaciones:** Respuesta por defecto cuando pregunta el manifiesto: Tranquilo buscalo con Calma estaremos aquí esperando el tiempo que necesites. Posterior ello buscamos la información y damos el número del despachador. Si no tiene número de manifiesto preguntamos por: Placa, CC conductor, Cedula Titular o Poseedor, Fecha de viaje, Origen y Destino (Para validar que si sea). Redirigir al embajador del equipo de Yolanda.
- **Sugerencia:** Embajador central- tarea jira
- **Archivo fuente:** DATA SMARTCARGO/ DIRECTORIO OPL CARGA

### Fila 16 → `estado_factura_electronica`

**Pregunta:** Como puedo verificar si mi factura electronica fue aceptada, rechazada o se encuentra pendiente por revisar.

- **Tema:** FACTURA ELECTRONICA
- **Quién pregunta:** POSEEDOR
- **Acción de la IA:** BUSCAR DRIVE FACTURACIÓN
- **Funcionario OPL:** SOFIA Y HAMILTON
- **Flujo e historia:** La IA debera preguntar el número de identificación y nombre de quien emite la factura o titular/ poseedor, remitente y el número de factura para que pueda ser buscada en el drive de facturación y esta le informara el estado en que se encuentra (Aceptada, rechazada, pendiente por aceptar). Si la factura se encuentra aceptada, le enviara el directorio de embajadores para su liquidación. Si la factura se encuentra rechazada, se le notificara el motivo del rechazo. Es posible preguntar: Quieres comunicarte con el área de facturación?. En caso que, Si la factura se encuentra pendiente por aceptar, la IA le informara que debe comunicarse con el embajador central.
- **Observaciones:** Redirigir al embajador del equipo de Yolanda.
- **Preguntas al desarrollador:** En caso que no conozcan el número de factura completa se filtrara?. Se pueden solicitar los 3 ultimos 3 digitos? o se necesita el número de factura completo
- **Sugerencia:** Remitir al despachador para que brinde la infromación para la correcta facturación, en caso que no exista una respuesta, tarea sofia. La factura no llego a la plataforma, POR FAVOR VALIDAR QUE LA INOFRMACIÓN SEA CORRECTA y enviar imagenes.
- **Archivo fuente:** DRIVE FACTURA ELECTRONICA
- **Tipo de respuesta:** Automatizacion
- **Estado de revisión:** ok

### Fila 17 → `facturacion_electronica_envio`

**Pregunta:** Cual es el correo para el envio de la factura electronica

- **Tema:** FACTURA ELECTRONICA
- **Quién pregunta:** POSEEDOR
- **Acción de la IA:** MOSTAR ARCHIVO DE WORD, PDF, O IMAGEN A CREAR
- **Funcionario OPL:** SOFIA Y HAMILTON
- **Flujo e historia:** La IA enviara un archivo PDF (FACTURACIÓN OPL GHC 2025) donde se muestra el correo de recepción de facturas, además, informará en que formato debe ser enviada para que sea recibida correctamente en la plataforma de facture.
- **Sugerencia:** La sra ivone me enviaa una imagen más completa
- **Archivo fuente:** RECURSOS EN PDF, PGN, .DOCX - INFORMACIÓN FACTURACIÓN OPL Y GHC
- **Tipo de respuesta:** Automatica
- **Estado de revisión:** ok

### Fila 18 → `facturacion_electronica_envio`

**Pregunta:** Elabore la factura del viaje y ahora tengo un ajuste, necesito que me confirmes que puedo hacer en ese caso?.

- **Tema:** FACTURA ELECTRONICA
- **Quién pregunta:** POSEEDOR
- **Acción de la IA:** REEDIRECCION DE LA ACCION A UN WATHSAPP
- **Funcionario OPL:** SOFIA Y HAMILTON
- **Flujo e historia:** La IA debera preguntar el número de identificación y nombre de quien emite la factura o titular/ poseedor, remitente y el número de factura para luego, redirigir la solicitud a Sofia. Mensaje que podemos utilizar" Tu solicitud será gestionada por el área de encargada. Te contactaremos en un plazo de pocas horas para brindarte la información solicitada."
- **Observaciones:** A futuro: Se crea una tarea en Jira.
- **Preguntas al desarrollador:** *Cuando se redireccione la solicitud, es posible traer información ya brindada?
- **Archivo fuente:** DRIVE FACTURA ELECTRONICA
- **Tipo de respuesta:** Ticket en Jira
- **Criticidad:** BAJA
- **Estado de revisión:** modificada

### Fila 19 → `firma_digital_sobres`

**Pregunta:** Cómo puedo validar si todas los sobres o estampillas fueron firmados. Como puedo saber si mis firmas estan completas?.

- **Tema:** FIRMA DIGITAL
- **Quién pregunta:** CONDUCTOR Y POSEEDOR
- **Acción de la IA:** BUSCAR DRIVE CONTROL DE SOBRES FIRMADOS
- **Funcionario OPL:** SOFIA Y HAMILTON
- **Flujo e historia:** La IA conociendo el número de manifiesto, y lo buscará en el drive (control sobres firmados) para poder brindarle la información al titular.
- **Tipo de respuesta:** Automatizacion

### Fila 20 → `oferta_carga_nacional`

**Pregunta:** Donde o con quien puedo enturnarme ya me encuentro disponible, Que viajes hay, Quiero cargar con OPL

- **Tema:** OFERTA DE CARGA
- **Quién pregunta:** CONDUCTOR
- **Acción de la IA:** REEDIRECCION DE LA ACCION A UN WATHSAPP
- **Funcionario OPL:** MARILUZ
- **Flujo e historia:** La IA, preguntara en que Ciudad se encuentra y de alli se desplegara el directorio OPL de las agencias encargadas de asignar viajes.

### Fila 21 → `oferta_carga_nacional`

**Pregunta:** Que tipo de carga es, y como de ser el tipo de trailer y que accesorios o elementos para el cargue se requieren

- **Tema:** OFERTA DE CARGA
- **Quién pregunta:** CONDUCTOR
- **Acción de la IA:** MOSTAR ARCHIVO DE WORD, PDF, O IMAGEN A CREAR
- **Funcionario OPL:** YOLANDA
- **Flujo e historia:** La IA le debe relacionar las caracteristicas de acuerdo a la oferta seleccionada

### Fila 22 → `oferta_carga_nacional`

**Pregunta:** Y que valor tiene el viaje

- **Tema:** OFERTA DE CARGA
- **Quién pregunta:** CONDUCTOR
- **Acción de la IA:** MOSTAR ARCHIVO DE WORD, PDF, O IMAGEN A CREAR
- **Funcionario OPL:** YOLANDA
- **Flujo e historia:** La IA le debe enviar el valor de la oferta seleccionada para que lo deje agendado

### Fila 23 → `valor_facturar_manifiesto`

**Pregunta:** Cual es el valor a facturar del manifiesto?.

- **Tema:** PAGOS
- **Quién pregunta:** POSEEDOR
- **Acción de la IA:** DATA SMARTCARGO
- **Funcionario OPL:** SOFIA Y HAMILTON
- **Flujo e historia:** La IA conociendo el número de manifiesto responderá *Valor total conductor* siempre y cuando se encuentre en estado CUMPLIDO. Si se encuentra en un estado diferente (En transito, pendiente) la IA lo redireccionara con el embajador central donde este le gestionará el recibido de los documentos de cumplido para que realicen el tramite y asi, le brindara el valor a facturar.
- **Archivo fuente:** DATA SMARTCARGO
- **Tipo de respuesta:** Automatizacion
- **Estado de revisión:** ok

### Fila 24 → `cronograma_pagos`

**Pregunta:** Cual es la fecha de corte para los pagos

- **Tema:** PAGOS
- **Quién pregunta:** CONDUCTOR Y POSEEDOR
- **Acción de la IA:** MOSTAR ARCHIVO DE WORD, PDF, O IMAGEN A CREAR
- **Funcionario OPL:** SOFIA Y HAMILTON
- **Flujo e historia:** La IA enviara una imagen donde se muestre los meses del año con sus respectivas fechas de corte, fechas del ultimo pago, y la fecha de apertura.
- **Archivo fuente:** RECURSOS EN PDF, PGN, .DOCX - CALENDARIO CON FECHAS DE CORTE DE CUMPLIDO Y LIQUIDACIÓN
- **Tipo de respuesta:** Automatica
- **Estado de revisión:** ok

### Fila 25 → `estado_programacion_pagos`

**Pregunta:** Los manifiestos se encuentran programados?, Cual es la fecha estimada del pago de los manifiestos?. Quiero información del pago del manifiesto.

- **Tema:** PAGOS
- **Quién pregunta:** POSEEDOR
- **Acción de la IA:** REEDIRECCION DE LA ACCION A UN WATHSAPP
- **Funcionario OPL:** SOFIA Y HAMILTON
- **Flujo e historia:** La IA conociendo el número de los manifiestos inicialmente, validará en el drive "DATA SMARTCARGO" si este manifiesto se encuentra en estado LIQUIDADO. Luego, ira al drive de la programación de pago. En caso que No aparezca se redireccionar a Sofia para que valide directamente si tiene alguna novedad o se encuentra en revisión para que pueda ser incluido en la programación de la semana en curso. En caso que Si, se le notificara que si se encuentra en la programación y sera cancelado en el transcurso de la semana. En caso que el Manifiesto se encuentre en un estado distinto "Cumplido, pendiente, Preliquidado" se redirige la solicitud al embajador Central.
- **Tipo de respuesta:** Automatizacion
- **Estado de revisión:** Modificado

### Fila 26 → `pagos_descuentos_prestamos`

**Pregunta:** Cuales fueron los descuentos y/o prestamos aplicados en el pago y que manifiestos fueron cancelados?

- **Tema:** PAGOS
- **Quién pregunta:** POSEEDOR
- **Acción de la IA:** REEDIRECCION DE LA ACCION A SOFIA
- **Funcionario OPL:** SOFIA Y HAMILTON
- **Flujo e historia:** La IA debe solicitar el número de identificación del titular, la fecha en que fue recibida la consignación y la información de quien recibiste el deposito. En caso que sea OPL, se redirige a Sofia y en caso de ser Portcargo se redirecciona a el correo ( solicitudesanticipos@portcargo.com.co)
- **Observaciones:** La empresa de quien recibiste el dinero o proveedor (OPL y Port Cargo), Quien hizo el pago, Aclarar si no sabe el termino . Hacemos creación de tarea Jira con la informacón solicitada al usuario para que Sofia haga el seguimiento y envio de correo.
- **Tipo de respuesta:** Ticket en Jira
- **Criticidad:** ALTA
- **Estado de revisión:** ok

### Fila 27 → `cronograma_pagos`

**Pregunta:** Cuales son los medios de pagos?, hay algun descuento? y cual es el tiempo de pago?

- **Tema:** PAGOS
- **Quién pregunta:** POSEEDOR
- **Acción de la IA:** DAR UNA RESPUESTA FIJA EN ARCHIVO DE PREGUNTAS Y RESPUESTAS A CREAR
- **Funcionario OPL:** SOFIA Y HAMILTON
- **Flujo e historia:** La IA enviara una imagen donde se muestre los medios de pago con su respectivo detalle. Es decir, cuando eliga pronto pago le informara que el pago es de inmediato una vez firme el sobre No.6 y el porcentaje de descuento que realiza PC1 (3,5%+ Costo de la transacción). Transferencia normal, el pago es consignado de 8 a 15 días posterior a la fecha de liquidación, se consigna el saldo completo.
- **Observaciones:** Imagenen medio de pago OPL-GHC. Validar ionternamente con Tesoreria/Area legal lo del tiempo y días de consignación
- **Tipo de respuesta:** Automatica
- **Estado de revisión:** pdt imagen de medios de pago

### Fila 28 → `pendientes_pago`

**Pregunta:** Que tengo pendiente por pago?, por que no me han cancelado.

- **Tema:** PAGOS
- **Quién pregunta:** POSEEDOR
- **Acción de la IA:** DATA SMARTCARGO
- **Funcionario OPL:** EQUIPO
- **Flujo e historia:** la IA preguntará el número de identificación del poseedor, se validara automaticamente en el drive DATA SMARTCARGO y se enviara la información al solicitante de los manifiestos que se encuentran en estado CUMPLIDO. en caso que requiera más información se compartira el directorio de embajadores para gestionar lo pendiente.
- **Observaciones:** Redirección a Sofia siempre y cuando el manifiesto este liquidado. En caso de otro estado compartir números de embajador de origen y destino Mostrar el listado de manifiestos Liquidados y mostrar conteo de manifiestos en otros estados.
- **Sugerencia:** Compartir números de embajador de origen y destino
- **Archivo fuente:** DATA SMARTCARGO
- **Tipo de respuesta:** Automatizacion
- **Estado de revisión:** MODIFICADO

### Fila 29 → `pagos_descuentos_prestamos`

**Pregunta:** Necesito las liquidaciones y el soporte de pago

- **Tema:** PAGOS
- **Quién pregunta:** POSEEDOR
- **Acción de la IA:** REEDIRECCION DE LA ACCION A SOFIA
- **Funcionario OPL:** SOFIA Y HAMILTON
- **Flujo e historia:** La IA debera preguntar por el número de los manifiestos y el correo donde quiere recibir la información. De esta manera Sofia le dará respuesta via correo en un lazo de tiempo de 48 horas habiles. (Tarea mediante jira)
- **Observaciones:** OPL: Validar con Jurida para el envio de soportes de pago. Lo usan normalmente para el area contable. En un primer paso damos información del que pago que fecha fue efectuado y valor. Si quieres un soporte indicanos el correo y enviaremos el soporte de pago.
- **Archivo fuente:** DATA SMARTCARGO
- **Tipo de respuesta:** Ticket en Jira
- **Criticidad:** ALTA
- **Estado de revisión:** OK

### Fila 30 → `pagos_datos_bancarios`

**Pregunta:** Necesito actualizar mis datos bancarios

- **Tema:** PAGOS
- **Quién pregunta:** POSEEDOR
- **Acción de la IA:** REEDIRECCION DE LA ACCION A UN WATHSAPP
- **Funcionario OPL:** SOFIA Y HAMILTON
- **Flujo e historia:** La IA debera preguntar el número de identificación y solicitar el pdf del certificado bancario, luego, se redirecciona al equipo de Habilitación y tesoreria.
- **Tipo de respuesta:** Ticket en Jira
- **Criticidad:** ALTA
- **Estado de revisión:** OK

### Fila 31 → `pagos_descuentos_prestamos`

**Pregunta:** Necesito un estado de cuenta o estado de cartera / Quiero saber lo que me han pagado desde x fecha a tal fecha / quiero saber que me pagaron en el 2025 con estas placas / notificación de cartera vencida

- **Tema:** PAGOS
- **Quién pregunta:** POSEEDOR
- **Acción de la IA:** REEDIRECCION DE LA ACCION A SOFIA
- **Funcionario OPL:** SOFIA Y HAMILTON
- **Flujo e historia:** La IA debera solicitar el número de identificación del titular, el rango de fecha que necesita el estado de cuenta y correo donde quiera recibir la información. Sofia dará respuesta via correo en un lazo de tiempo de 48 horas hábiles.
- **Observaciones:** Mostrar un resumen el listado de manifiestos en cada uno de los estados y el total de lo pagado. Posteriormente solicitamos el correo para que se envie el estado de cuenta detallado.
- **Archivo fuente:** DATA SMARTCARGO
- **Tipo de respuesta:** Ticket en Jira, Automatizacion
- **Estado de revisión:** OK

### Fila 32 → `polizas_trayecto`

**Pregunta:** Cual es el concepto de la poliza, que cubre y cuando se activa?

- **Tema:** POLIZAS DE TRAYECTO
- **Quién pregunta:** POSEEDOR
- **Acción de la IA:** DAR UNA RESPUESTA FIJA EN ARCHIVO DE PREGUNTAS Y RESPUESTAS A CREAR
- **Funcionario OPL:** SOFIA Y HAMILTON
- **Flujo e historia:** La IA informará que corresponde a una poliza de trayecto desde el origen hasta el destino, cubre ACCIDENTES PERSONALES, AMPARO BÁSICO RCE TRAYECTO y ANEXO DE ATENCION MÉDICA (Gastos Médicos por Accidente). Esta se activa ante la ocurrencia de algun siniestro o accidente el la ruta. En caso que el titular requiere información más puntual correspondiente a un número de manifiesto se redirige la solicitud a la persona encarga y se envia el certificado de poliza que se exporta desde smart en el modulo de remesa y manifiestos.
- **Tipo de respuesta:** Automatica, Redireccion
- **Estado de revisión:** OK

### Fila 33 → `pqr_quejas`

**Pregunta:** Quiero informar sobre una QUEJA, RECLAMO, PETICIÓN, situación ocurrida con OPL

- **Tema:** QUEJAS PQR
- **Quién pregunta:** CONDUCTOR Y POSEEDOR
- **Acción de la IA:** REEDIRECCION DE LA ACCION A UN WATHSAPP
- **Funcionario OPL:** YOLANDA
- **Observaciones:** Se muestra el link de la pqr https://www.kawak.com.co/oplcarga/pqrs/pqrs_form.php? y un mensaje disculpando con los inconvenientes presentado
- **Tipo de respuesta:** Automatica
- **Estado de revisión:** OK

### Fila 34 → `vehiculos_equipos`

**Pregunta:** alquileres y/o compra de vanes, furgones, traileres, tanques, camabaja, carroseria, mula, cabezote, vehiculo, minimula, turbo (todo tipo de camio de carga pesada)

- **Tema:** TEMAS VARIOS
- **Quién pregunta:** CONDUCTOR Y POSEEDOR
- **Acción de la IA:** REEDIRECCION DE LA ACCION A UN WATHSAPP
- **Funcionario OPL:** SOFIA Y HAMILTON
- **Flujo e historia:** La IA debera preguntará al solicitante si va a cargar con OPL o con GHC, que tipo de trailer necesita?. Se debe redirigir al encargado (Leonardo Solano Celular: 3123647391)
- **Tipo de respuesta:** Redireccion
- **Estado de revisión:** modifiCADO

### Fila 35 → `carga_internacional`

**Pregunta:** Quiero saber acerca de viajes disponibles en carga internacional, que tipo de carga, la ruta y que tipo de vehiculo necesita, por que frontera estan transitando

- **Tema:** TEMAS VARIOS
- **Quién pregunta:** CONDUCTOR Y POSEEDOR
- **Acción de la IA:** REEDIRECCION DE LA ACCION A UN WATHSAPP
- **Funcionario OPL:** SOFIA Y HAMILTON
- **Flujo e historia:** En minutos te estaremos redirigiendo con el ingeniero del área. William Jaimes Cel: 3008102950
- **Observaciones:** OPL tiene un departamento de carga internacional escribe a xxx y contactate con el area de carga internacional
- **Tipo de respuesta:** Redireccion
- **Estado de revisión:** OK

### Fila 36 → `horarios_transito`

**Pregunta:** Cuál es el horario establecido para tránsito?, Hasta que horas puedo transitar?, Donde puedo parquear / pernoctar?. Puedo tomar un desvio?

- **Tema:** TRAFICO Y TRANSITO
- **Quién pregunta:** CONDUCTOR
- **Acción de la IA:** REEDIRECCION DE LA ACCION A UN WATHSAPP
- **Funcionario OPL:** SOFIA Y HAMILTON
- **Flujo e historia:** La IA debera preguntar el cliente con el que este cargado, origen y destino del viaje. para asi filtrar en el drive por la hoja del cliente para notificar el horario de transito y el punto de pernote.
- **Tipo de respuesta:** Automatica, Redireccion

### Fila 37 → `direccion_cargue_descargue`

**Pregunta:** Me podrias informar acerca de la direccion actualizada del cargue, descargue

- **Tema:** TRAFICO Y TRANSITO
- **Quién pregunta:** CONDUCTOR
- **Acción de la IA:** REEDIRECCION DE LA ACCION A UN WATHSAPP
- **Funcionario OPL:** SOFIA Y HAMILTON
- **Flujo e historia:** La IA conociendo el número de manifiesto Esto, se redireccionará al despachador. (Directorio OPL)
- **Observaciones:** Redirección a seguridad y trafico
- **Archivo fuente:** DATA SMARTCARGO/ DIRECTORIO OPL
- **Tipo de respuesta:** Redireccion

### Fila 38 → `vetos_sanciones`

**Pregunta:** ¿porque la placa y el conductor esta vetada?

- **Tema:** TRAFICO Y TRANSITO
- **Quién pregunta:** CONDUCTOR Y POSEEDOR
- **Acción de la IA:** REEDIRECCION DE LA ACCION A UN WATHSAPP
- **Funcionario OPL:** SOFIA Y HAMILTON
- **Flujo e historia:** La IA redirecciona la solicitud al supervisor de trafico y seguridad en turno (embajador)
- **Observaciones:** Que por motivos de seguridad no podemos dar la información en este momento dirigete a este xx y haz la solicitud.
- **Tipo de respuesta:** Redireccion

### Fila 39 → `contenedores_citas`

**Pregunta:** Necesito una citas de retiro de contenedores (llenos o vacio)

- **Tema:** CITAS
- **Quién pregunta:** CONDUCTOR
- **Acción de la IA:** REEDIRECCION DE LA ACCION A UN WATHSAPP
- **Funcionario OPL:** SOFIA Y HAMILTON
- **Flujo e historia:** La IA solicita ciudad del descargue, para redireccionar al contacto de la agencia (Directorio OPL)
- **Observaciones:** Se tiene en cuenta los auxiliares de despacho de cada ciudad.
- **Archivo fuente:** DATA SMARTCARGO/ DIRECTORIO OPL
- **Tipo de respuesta:** Redireccion, Automatizacion

### Fila 40 → `contenedores_citas`

**Pregunta:** Hay algun costo por citas anuladas o incumplidas

- **Tema:** CITAS
- **Quién pregunta:** CONDUCTOR
- **Acción de la IA:** REEDIRECCION DE LA ACCION A UN WATHSAPP
- **Funcionario OPL:** SOFIA Y HAMILTON
- **Flujo e historia:** La IA redirecciona la solicitud al equipo de contenedores y via whatsapp se le informa el estado de cuenta en el patio correspondiente.
- **Tipo de respuesta:** Redireccion

### Fila 41 → `anticipo_fecha_soporte_ach`

**Pregunta:** Cuanto tiempo demora el ciclo ach (otros bancos). Por que aún no se refleja la consignación?

- **Tema:** ANTICIPO
- **Quién pregunta:** CONDUCTOR
- **Acción de la IA:** DAR UNA RESPUESTA FIJA EN ARCHIVO DE PREGUNTAS Y RESPUESTAS A CREAR
- **Funcionario OPL:** SOFIA Y HAMILTON
- **Flujo e historia:** La IA informara que si la transferencia fue realizada antes de 3:00 P.M, aplica de 4:00 P.M a 6:00 P.M del mismo día. En caso que hayan realizando la transferencia despues de 3:00 P.M el pago aplicaria hasta el día siguiente. En caso que la transferencia sea realizada viernes, despues de 3:00 pm el pago se estaria aplicando hasta el siguiente día habil.
- **Observaciones:** En caso de que hayas recibido la confirmación de tu pago o anticipo deberas esperar un tiempo prudente .... lo de la celda información
- **Tipo de respuesta:** Automatica
- **Estado de revisión:** OK

### Fila 42 → `vehiculos_equipos`

**Pregunta:** ventas de vanes, furgones, traileres, tanques, camabaja, carroseria

- **Tema:** TEMAS VARIOS
- **Quién pregunta:** CONDUCTOR Y POSEEDOR
- **Acción de la IA:** REEDIRECCION DE LA ACCION A UN WATHSAPP
- **Funcionario OPL:** SOFIA Y HAMILTON
- **Flujo e historia:** La IA consultara que tipo de trailer esta interesado en comprar y se le redirige a Bayron Torres.
- **Observaciones:** 3102624744.0
- **Tipo de respuesta:** Redireccion
- **Estado de revisión:** OK

### Fila 43 → `consultar_numero_manifiesto`

**Pregunta:** No conozco el número de manifiesto, no tengo el número de manifiesto

- **Tema:** TEMAS VARIOS
- **Quién pregunta:** CONDUCTOR
- **Acción de la IA:** DATA SMARTCARGO
- **Funcionario OPL:** EQUIPO
- **Flujo e historia:** La IA solicitará la placa, revisara en el drive data smartcargo y le enviara la información de los ulitmos viajes realizados.
- **Observaciones:** 5 ultimos viajes
- **Archivo fuente:** DATA SMARTCARGO
- **Tipo de respuesta:** Automatizacion
- **Estado de revisión:** OK

### Fila 44 → `cronograma_pagos`

**Pregunta:** No se como cobrar mi saldo?

- **Tema:** TEMAS VARIOS
- **Quién pregunta:** CONDUCTOR Y POSEEDOR
- **Acción de la IA:** MOSTAR ARCHIVO DE WORD, PDF, O IMAGEN A CREAR
- **Funcionario OPL:** EQUIPO
- **Flujo e historia:** La IA enviará el instructivo de como se cobra un saldo. (En proceso)
- **Observaciones:** PENDIENTE DE ARCHIVO CON EQUIPO CALIDAD

### Fila 45 → `anticipo_fecha_soporte_ach`

**Pregunta:** Necesito el soporte de pago del anticipo

- **Tema:** ANTICIPO
- **Quién pregunta:** Tercero
- **Acción de la IA:** REEDIRECCION DE LA ACCION A UN WATHSAPP
- **Funcionario OPL:** EQUIPO
- **Flujo e historia:** La IA solicitara el número de manifiesto, y solicitamos confirmar el correo electronico para crear la tarea en JIRA
- **Tipo de respuesta:** Ticket en Jira
- **Estado de revisión:** OK

### Fila 46 → `liquidacion_manifiesto`

**Pregunta:** Ya emiti la factura y no me han cancelado. Necesito liquidar el manifiesto y con quien lo puedo liquidar?

- **Tema:** PAGOS
- **Quién pregunta:** POSEEDOR
- **Acción de la IA:** REEDIRECCION DE LA ACCION A UN WATHSAPP
- **Funcionario OPL:** EQUIPO
- **Flujo e historia:** La IA debera preguntar el número manifiesto, nombre de quien emite la factura o titular/ poseedor, remitente para luego, redirigir al embajador central mediante JIRA. y este gestionara la liquidación. Cuando consulten por el contacto de la persona que liquida el viaje se redireccionara al embajador central.
- **Archivo fuente:** DATASMARTCARGO/DIRECTORIO EMBAJADORES
- **Tipo de respuesta:** Ticket en Jira, Automatizacion

### Fila 47 → `emergencias_via`

**Pregunta:** Que hacer en caso que me quede varado?, Que hacer en caso de hurto o saqueo de la mercancia?

- **Tema:** TEMAS VARIOS
- **Quién pregunta:** CONDUCTOR
- **Acción de la IA:** DAR UNA RESPUESTA FIJA EN ARCHIVO DE PREGUNTAS Y RESPUESTAS A CREAR
- **Funcionario OPL:** SOFIA Y HAMILTON
- **Estado de revisión:** OK

## Hoja «Preguntas Iniciales» (levantamiento previo)

| Fila | Quién | Pregunta | Fuente indicada | Skill |
|---|---|---|---|---|
| 3 | Conductor | 1. Que viajes hay ? | Creacion pedido bodega de datos dinamica | `oferta_carga_nacional` |
| 4 | Conductor | 2. Y que valor tiene el viaje? | Creacion pedido bodega de datos dinamica | `oferta_carga_nacional` |
| 5 | Conductor | 3. Como debe ir el vehiculo? | Creacion pedido bodega de datos dinamica | `oferta_carga_nacional` |
| 6 | Conductor | 4. Si el anticipo es mas del 80% | Dependiendo el cliente | `sobre_anticipo` |
| 7 | Conductor | 5. Cuando puedo entregar ? | Creacion pedido bodega de datos dinamica | `direccion_cargue_descargue` |
| 8 | Conductor | 6. Hasta que horas puedo transitar? | Horarios trafico | `horarios_transito` |
| 9 | Conductor | 7. En donde puedo cumplir ? | Directorio de agencias | `manifiesto_cumplimiento` |
| 10 | Conductor | 8. Puedo cumplir con fotos ? | Maestra clientes | `manifiesto_cumplimiento` |
| 11 | Conductor | 9. No me ha llegado anticipo | Se direcciona al despachador | `anticipo_no_recibido` |
| 12 | Conductor | 10. Tengo pendiente un ajuste | Se direcciona al despachador | `ajustes_pendientes` |
| 17 | Poseedor / Administrador / Contador | 1. Para confirmar un pago de un manifiesto ( verificacion para liquidar ) | Consulta en SMART | `estado_programacion_pagos` |
| 18 | Poseedor / Administrador / Contador | 2. En que estado se encuentra el manifiesto ? | Consulta en SMART | `estado_manifiesto` |
| 19 | Poseedor / Administrador / Contador | 3. Porque tanto descuento , preguntan por los valores del pronto | Base PORTCARGO | `cronograma_pagos (descuento pronto pago) / pagos_descuentos_prestamos` |
| 20 | Poseedor / Administrador / Contador | 4. A que se debe la poliza y que cubre? | Creacion pedido bodega de datos dinamica | `polizas_trayecto` |
| 21 | Poseedor / Administrador / Contador | 5. Me puede informar cuales son los valores a facturar ? | Consulta en SMART | `valor_facturar_manifiesto` |
| 22 | Poseedor / Administrador / Contador | 6. Cual es el motivo por el cual rechazaron la factura | Facturacion electronica | `estado_factura_electronica` |
| 23 | Poseedor / Administrador / Contador | 7.Porque aun no recibo el pago si ya facturamos ? | Facturacion electronica | `facturacion_electronica_envio` |
| 24 | Poseedor / Administrador / Contador | 8. Cuando me cancelan el manifiesto? | Tesoreria | `estado_programacion_pagos` |
| 25 | Poseedor / Administrador / Contador | 9. Cuales son los medios de pago tienen? |  | `cronograma_pagos` |
| 26 | Poseedor / Administrador / Contador | 10. Cada cuanto se realizan los pagos ? | Tesoreria | `cronograma_pagos` |
| 27 | Poseedor / Administrador / Contador | 11. En cuanto tiempo llega la transferencia? |  | `anticipo_fecha_soporte_ach (ciclo ACH)` |
| 28 | Poseedor / Administrador / Contador | 12. Para saber que manifiestos me cancelaron? | Consulta comprobantes | `pagos_descuentos_prestamos` |
| 29 | Poseedor / Administrador / Contador | 13. Me puede enviar las liquidaciones ? | Consulta en SMART | `pagos_descuentos_prestamos` |
| 30 | Poseedor / Administrador / Contador | 14. Necesito un estado de cuenta | Tesoreria | `pagos_descuentos_prestamos` |
| 31 | Poseedor / Administrador / Contador | 15.Cuales fueron los descuentos aplicados en el pago? | Estados de cuenta | `pagos_descuentos_prestamos` |
| 32 | Poseedor / Administrador / Contador | 16. el valor consignado es menor al que esperaba? | Consulta en SMART | `anticipo_descuento_valor_menor (si es anticipo) / pagos_descuentos_prestamos (si es saldo)` |
| 33 | Poseedor / Administrador / Contador | 17. Me envia el soporte de pago? | Consulta comprobantes | `anticipo_fecha_soporte_ach (anticipo) / pagos_descuentos_prestamos (saldo)` |
| 34 | Poseedor / Administrador / Contador | 18. Con quien puedo comunicarme para confirmar un pago? | Directorio de Agencias | `estado_programacion_pagos / directorio_agencias` |
| 35 | Poseedor / Administrador / Contador | 19. Recibi una consignacion y no se que manifiestos corresponden para aplicar en mi contabilidad | Tesoreria | `pagos_descuentos_prestamos` |
| 36 | Poseedor / Administrador / Contador | 20. Como hago para unos certificados tributarios ? | Direccionar impuestos | `certificados_tributarios` |
| 37 | Poseedor / Administrador / Contador | 21. Como hago para una cerficación laboral ( cantidad de viajes OPL ) ? | No se ha definido quien los expide | `certificados_tributarios (referencia comercial)` |
| 41 | Agencia | Ustedes recibieron documentos de la placa XXXX ? | Agencista | `guias_devueltas_recepcion` |
| 42 | Agencia | A donde envio los cumplidos del cliente XXX ? | Creacion pedido bodega de datos dinamica | `manifiesto_cumplimiento` |
| 43 | Agencia | Cual es el correo paraa certificaciones tributarias ? | Direccionar impuestos | `certificados_tributarios` |
| 44 | Agencia | Realizan consultas de facturacion electronica | Facturacion electronica | `estado_factura_electronica` |

## Novedades a medir (Hoja2)

- Demora en pagos
- Demora en cumplir
- Demora en liquidar
- Proceso de aceptación de factura
- Liquidaciones incompletas

## Drives y responsables (hoja «Drive, Contactos»)

| Proceso | Responsable | Columnas necesarias |
|---|---|---|
| AJUSTE | Hamilton | Manifiesto |
| PROGRAMACIÓN | Tesoreria | Manifiesto, fecha de liquidación, tesoreria |
| CUMPLIDO |  |  |
| TRAFICO Y SEGURIDAD | Walter, equipo de trafico |  |
| SOBRES FIRMADOS |  |  |
| FACTURACIÓN |  |  |

Los links de los drives están en el Excel; no se copian aquí ni a las skills (Sofi no tiene acceso a Drive: los datos llegan por las tools de n8n).
