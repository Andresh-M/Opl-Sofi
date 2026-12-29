# Agent Tools

Herramientas HTTP (webhooks n8n) disponibles para el agente Sofi. Fuente: [data/agent_tools.json](../data/agent_tools.json). Los valores secretos de headers se omiten.

| Tool | Activa | Parámetros | Descripción |
|---|---|---|---|
| [`ajuste_mtfo`](ajuste_mtfo.md) | ✅ | `n_manifiesto` | Devuelve los ajustes de un manifiesto: motivo y cuenta por pagar. Necesita el número de manifiesto. Úsala cuando el usuario pregunta por un … |
| [`buscar_mtfo`](buscar_mtfo.md) | ✅ | `placa` | Busca los últimos manifiestos de una placa. Necesita una placa escrita por el usuario o traída por `consultar_tercero`: 3 letras y 3 dígitos… |
| [`consulta_despachador`](consulta_despachador.md) | ✅ | `numero_manifiesto` | Devuelve la ciudad de origen y la de destino de un manifiesto, para saber qué agencia lo atiende. Necesita el número de manifiesto. No sirve… |
| [`consulta_felectronica`](consulta_felectronica.md) | ✅ | `remitente`, `n_documento`, `n_identificacion` | Devuelve si una factura electrónica fue aceptada, rechazada o está pendiente. Necesita tres datos dados por el usuario: número de factura, n… |
| [`consulta_fmtfo`](consulta_fmtfo.md) | ⛔ | `n_manifiesto` | Retorna el valor total a facturar de un manifiesto. La respuesta varía según el estado del manifiesto en el sistema. |
| [`consultar_tercero`](consultar_tercero.md) | ✅ | `telefono` | Datos del tercero registrado con el número de WhatsApp: placas, correos y terceros, cada uno con nombre, identificación, correos y placas. Ú… |
| [`consulta_oferta`](consulta_oferta.md) | ✅ | `tipo_trailer`, `ciudad_origen`, `ciudad_destino` | Busca viajes disponibles para cargar. Necesita tres datos dados por el usuario: ciudad de origen, ciudad de destino y tipo de tráiler. No si… |
| [`crear_ticket_jira`](crear_ticket_jira.md) | ✅ | `labels`, `summary`, `asignado`, `categoria`, `prioridad`, `descripcion`, `numero_manifiesto`, `responsable_account_id`, `correo_transportador`, `telefono_transportador` | Crea un caso para que lo atienda un asesor. Úsala solo cuando la habilidad lo indica y el usuario ya dio todos los datos que esa habilidad p… |
| [`get_manifest_status`](get_manifest_status.md) | ✅ | `numero_manifiesto` | Consulta un manifiesto: estado, datos del viaje y del pago. Necesita el número de manifiesto que dio el usuario o que devolvió `buscar_mtfo`… |
