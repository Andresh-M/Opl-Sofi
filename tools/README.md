# Agent Tools

Herramientas HTTP (webhooks n8n) disponibles para el agente Sofi. Fuente: [data/agent_tools.json](../data/agent_tools.json). Los valores secretos de headers se omiten.

| Tool | Activa | Parámetros | Descripción |
|---|---|---|---|
| [`ajuste_mtfo`](ajuste_mtfo.md) | ✅ | `n_manifiesto` | Retorna el motivo de ajuste y la cuenta por pagar (CxP) aplicada a un manifiesto dado su número. |
| [`buscar_mtfo`](buscar_mtfo.md) | ✅ | `placa` | Retorna los últimos  manifiestos asociados a una placa de vehículo, ordenados de más reciente a más antiguo SIEMPRE que el usuario dé una pl… |
| [`consulta_despachador`](consulta_despachador.md) | ✅ | `numero_manifiesto` | Ubica el despachador/agencia de un manifiesto: devuelve ciudad de origen y de destino. Úsala cuando solo hace falta saber con qué agencia o … |
| [`consulta_felectronica`](consulta_felectronica.md) | ✅ | `remitente`, `n_documento`, `n_identificacion` | Retorna el estado de aceptación de una factura electrónica. Se requiere el número de documento, el nombre del remitente y su número de ident… |
| [`consulta_fmtfo`](consulta_fmtfo.md) | ⛔ | `n_manifiesto` | Retorna el valor total a facturar de un manifiesto. La respuesta varía según el estado del manifiesto en el sistema. |
| [`consultar_tercero`](consultar_tercero.md) | ✅ | `telefono` | Datos del tercero registrado con el número de WhatsApp. Devuelve placas (todas), correos y terceros: cada uno con nombre, identificacion, corr… |
| [`consulta_oferta`](consulta_oferta.md) | ✅ | `tipo_trailer`, `ciudad_origen`, `ciudad_destino` | Busca ofertas de CARGA DISPONIBLE (viajes nuevos para cargar) por ciudad de origen, ciudad de destino y tipo de carga, cuando el conductor b… |
| [`crear_ticket_jira`](crear_ticket_jira.md) | ✅ | `labels`, `summary`, `asignado`, `categoria`, `prioridad`, `descripcion`, `numero_manifiesto`, `responsable_account_id`, `correo_transportador`, `telefono_transportador` | Crea un ticket en Jira. `asignado` es obligatorio (sin él el ticket no se crea) y admite tres valores: "TATIANA" si el ticket lleva el label… |
| [`get_manifest_status`](get_manifest_status.md) | ✅ | `numero_manifiesto` | Consulta el estado de un manifiesto por su número (solo dígitos, ej. 903788). Devuelve el estado (CUMPLIDO, EN TRANSITO, PENDIENTE, LIQUIDAD… |
