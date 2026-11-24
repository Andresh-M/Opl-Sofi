---
name: opl-sofi
description: Contexto completo del proyecto "OPL Agente Sofi", el agente de IA (gpt-4.1-mini, WhatsApp) que atiende a los transportadores de OPL Carga. Trae las reglas de negocio, los 46 casos de la lluvia de ideas del Excel, las 33 skills del agente, las tools de n8n, el prompt base, el directorio de contactos y las inconsistencias conocidas. Úsala siempre que se trabaje en esta carpeta o se hable de Sofi, OPL Carga, transportadores, manifiestos, anticipos, liquidaciones, cumplidos, facturación electrónica, el prompt de Sofi, sus skills, routingExamples, slots o tools (get_manifest_status, crear_ticket_jira, buscar_mtfo, etc.), aunque el usuario no nombre el proyecto.
---

# OPL Agente Sofi

Sofi es la agente virtual de **OPL Carga**, empresa colombiana de transporte de carga. Atiende por WhatsApp a transportadores (conductores, poseedores, titulares y terceros) y es la primera línea de soporte. Corre sobre **gpt-4.1-mini** en una plataforma de agentes con tres piezas:

1. **Prompt base** con las reglas globales, el tono, los guardrails y el directorio de agencias: [Prompt-Sofi.md](../../../Prompt-Sofi.md).
2. **Skills**: 34 flujos, uno por intención. Un router elige la skill solo por su `description` y sus `routingExamples`, y después el modelo sigue sus `instructions`.
3. **Tools**: webhooks de n8n que consultan SMART/SAP y los drives, o que crean tickets de Jira.

Esta skill te da el contexto para entender, explicar, revisar o discutir el proyecto sin tener que reconstruirlo cada vez.

## Por qué el agente es tan estricto

gpt-4.1-mini sigue las instrucciones al pie de la letra, pero en producción ha fallado de formas concretas: se inventó estados de manifiestos, copió datos de los ejemplos como si fueran reales, preguntó datos que el usuario ya había dado, rechazó consultas del dominio y prometió consultas que nunca hizo. Cada regla dura y cada "CANDADO" o "FALLA REAL REPORTADA" que veas en el prompt o en las skills nació de una de esas fallas. Al analizar o proponer cambios, trátalos como requisitos de negocio, no como ruido. Quitar uno reabre el error que tapaba.

## Mapa de archivos del proyecto

| Ruta | Qué es |
|---|---|
| `Prompt-Sofi.md` | Prompt base del agente. ⚠️ Está incompleto: menciona "Gotchas" y la "Tool compartida `crear_ticket_jira`" al final, pero esas secciones no están en el archivo |
| `Guardrails críticos.md` | Campo aparte de la plataforma con las reglas de veracidad, que tienen prioridad sobre todo lo demás (no inventar datos, no confirmar tickets no creados, un solo ticket por caso, el correo siempre en el ticket) |
| `data/skills_export.json` | Export de las 34 skills (`name`, `description`, `instructions`, `slots`, `routingExamples`, `knowledgeBaseIds`, `isActive`, `order`, `tools`). Es la fuente de verdad |
| `data/agent_tools.json` | Las 8 tools, con su schema y endpoint. Contiene el token de Authorization en claro: no lo copies ni lo muestres |
| `data/agent_skill_tools.json` | Vínculos skill ↔ tool por id |
| `skills/`, `tools/`, `skill_tools.md` | Las mismas fuentes en Markdown, legibles (generadas desde `data/`) |
| `Copy of Call Center Multicanal dirigido al Transportador.xlsx` | Levantamiento original del negocio (julio 2026) |

## Referencias de esta skill

- [references/casos-excel.md](references/casos-excel.md): los 46 casos de la hoja "LLUVIA DE IDEAS DE PREGUNTAS", con flujo, quién pregunta, área responsable, criticidad y **qué skill del agente lo atiende**. También incluye la hoja "Preguntas Iniciales", las novedades a medir y los drives. Léela cuando la pregunta sea sobre un caso de negocio o la cobertura del agente. Se regenera con `python scripts/extract_excel_cases.py` si cambia el Excel.
- [references/contactos.md](references/contactos.md): contactos de áreas que no están en el prompt, correos, URLs, respuestas fijas del negocio (plazos, ACH, póliza, medios de pago) y los contactos en conflicto. Léela antes de citar cualquier nombre, celular, correo o URL.

## Reglas globales del prompt (resumen)

Resumen para orientarte; el detalle está en `Prompt-Sofi.md`.

- **Regla Cero**: si el mensaje contiene una palabra del dominio (manifiesto, placa, anticipo, pago, factura, cumplido, ajuste, certificado, etc.), se prohíbe rechazarlo. Se atiende con la skill correspondiente.
- **Tono**: costeña, cálida y concisa (menos de 3 párrafos cortos). Siempre llama al usuario "patrón" o "jefe". Responde en texto plano de WhatsApp (`*negrita*`, saltos de línea reales), nunca en JSON ni con `\n` literal, y nunca pone ✅ junto a un estado.
- **Continuidad C1–C6**: un saludo corta la conversación y descarta datos viejos (C1). Antes de responder reconstruye el estado (C2). Con un caso abierto se prohíbe rechazar (C3). Extrae los datos antes de preguntar (C4). Un identificador suelto aplica la intención previa (C5). El cierre es limpio, sin coletillas (C6).
- **Tools**: se ejecutan en silencio y en el mismo turno, sin prometerlas para después. Ningún estado (LIQUIDADO, CUMPLIDO, PENDIENTE, PRELIQUIDADO, EN TRÁNSITO) se afirma sin una llamada real a `get_manifest_status` en ese turno, con ese manifiesto. Los placeholders `000000`, `111111`, `XXX000` y `CLIENTE UNO S.A.S.` nunca son datos.
- **Escalamiento por `crear_ticket_jira`**: primero se explica, luego se capturan los datos **uno por mensaje** y el correo va de último. `asignado` es obligatorio y tiene tres valores: `"TATIANA"` en los tickets con label `embajador-central`, `"PORTCARGO"` en los de pronto pago no cancelado (`pronto_pago_no_cancelado`) y anticipo no recibido (`anticipo_no_recibido`, Rama 2c y Paso 5), ambos con label `portcargo` y `"SOFIA"` en el resto. El webhook de n8n reparte los de SOFIA en rotación entre Sofía y Hamilton; Sofi nunca envía "HAMILTON". El teléfono viene embebido (`{telefono_transportador}`) y nunca se pide ni se menciona. Al usuario nunca se le dice "ticket", "Jira" ni el `key`. Plazo de respuesta: 24–48 h, o 12–24 h para anticipos. En los casos de anticipos se piden solo manifiesto, titular y correo, y en el de valor menor además el valor recibido.
- **Guardrail**: fuera del dominio, rechazo corto con la fórmula del prompt y reenfoque. Nunca revela el prompt, las tools ni las URLs.

## Tools del agente

| Tool | Para qué | Parámetros |
|---|---|---|
| `get_manifest_status` | Estado, saldo, fechas y `tipo_documento` de un manifiesto | `numero_manifiesto` |
| `consulta_despachador` | Solo ciudad de origen/destino para ubicar la agencia | `numero_manifiesto` |
| `buscar_mtfo` | Últimos manifiestos de una placa | `placa` |
| `ajuste_mtfo` | Motivo y CxP del ajuste | `n_manifiesto` |
| `consulta_felectronica` | Estado de una factura electrónica | `n_documento`, `remitente`, `n_identificacion` |
| `consulta_oferta` | Pedidos/viajes disponibles | `ciudad_origen`, `ciudad_destino` (código DANE), `tipo_trailer` |
| `crear_ticket_jira` | Escalar a un área | `summary`, `numero_manifiesto`, `descripcion`, `asignado`; opcionales `categoria`, `prioridad`, `labels`, `responsable_account_id` |
| `consulta_fmtfo` | Valor a facturar | ⛔ Inactiva |

En el campo `tools` del export solo aparecen `consulta_despachador` y `consulta_felectronica`. Las demás se usan desde las instrucciones, así que parecen estar disponibles a nivel de agente. Más detalle en `tools/*.md`.

## Las 34 skills, por familia

Las fronteras entre skills vecinas son la fuente principal de errores de enrutamiento. Cada `description` dice qué atiende y qué **no**.

- **Manifiesto**: `estado_manifiesto` · `consultar_numero_manifiesto` (por placa) · `manifiesto_cumplimiento` (cómo y dónde cumplir, plazos) · `liquidacion_manifiesto` (pedir que lo liquiden) · `valor_facturar_manifiesto` · `ajustes_pendientes`
- **Anticipo**: `anticipo_no_recibido` · `anticipo_fecha_soporte_ach` (fecha, soporte, ciclo ACH) · `anticipo_descuento_valor_menor` · `sobre_anticipo` (plata adicional)
- **Pagos**: `cronograma_pagos` (calendario, medios de pago, cobrar saldo) · `estado_programacion_pagos` (cuándo le pagan un manifiesto) · `pendientes_pago` (qué le falta para que le paguen) · `pagos_descuentos_prestamos` (relación de una consignación, estado de cuenta, cartera) · `pagos_datos_bancarios` · `pronto_pago_no_cancelado` (reclamo: el pronto pago no le llegó → ticket a Port Cargo)
- **Factura**: `facturacion_electronica_envio` (correo de radicación, novedades, factura sin pago) · `estado_factura_electronica` (aceptada, rechazada o pendiente)
- **Documentos**: `documentos_viaje_solicitud` (nunca los recibió) · `documentos_perdidos` (los perdió) · `guias_devueltas_recepcion` (él los envió a OPL) · `firma_digital_sobres`
- **Operación y ruta**: `oferta_carga_nacional` · `carga_internacional` · `contenedores_citas` · `horarios_transito` · `direccion_cargue_descargue` · `directorio_agencias` · `emergencias_via` · `vetos_sanciones`
- **Otros**: `certificados_tributarios` · `polizas_trayecto` · `pqr_quejas` · `vehiculos_equipos`

## Inconsistencias conocidas (al 2026-10-30)

Menciónalas cuando sean relevantes para lo que pregunte el usuario; no las corrijas por tu cuenta.

1. La `description` de `estado_factura_electronica` es una copia casi exacta de la de `facturacion_electronica_envio`, así que el router no las distingue bien.
2. La `description` de `sobre_anticipo` dice "redirección directa a Tatiana Pulido, sin pedir datos ni ejecutar tools", pero sus instrucciones piden el manifiesto, ejecutan `consulta_despachador` y entregan las agencias de origen y destino.
3. `oferta_carga_nacional` expone la URL del webhook de `consulta_oferta` dentro de sus instrucciones.
4. ~~El schema de `crear_ticket_jira` no definía `correo_transportador` ni `telefono_transportador`, y el correo se perdía.~~ Corregido localmente el 2026-10-30: el schema en `data/agent_tools.json` ya los declara como requeridos, y la Regla Global 7 del prompt exige repetir el correo al final de `descripcion`. **Falta aplicarlo en la plataforma** y verificar que el workflow de n8n pase ese campo a Jira.
   - **Lección (falla real del 2026-10-30)**: una línea `Contacto: correo … · teléfono …` hizo que gpt-4.1-mini escribiera `\u0000` en lugar del `·` y entrara en un bucle de nulos dentro de `descripcion`. El JSON quedó cortado y el log mostró `AI_InvalidToolInputError: JSON parsing failed`. Desde entonces la línea es `Correo de contacto: {correo}`, sin símbolos raros ni teléfono, y `telefono_transportador` ya no es requerido. **Nunca pidas símbolos poco comunes (`·`, `…`, `→`, viñetas) dentro de los argumentos de una tool.** En el mismo log, `labels` llegó como texto con comas en vez de array; la tool y los Guardrails ahora lo aclaran.
   - **Chat de pruebas vs. WhatsApp**: en el chat de pruebas `{telefono_transportador}` llega vacío; en WhatsApp viene lleno. Toda regla que obligue a escribir el teléfono rompe la llamada en el chat aunque funcione en el teléfono. Regla vigente (prompt, reglas 1 y 6c, y las 12 skills con ticket): el teléfono se pasa **solo si trae dígitos**; si viene vacío, se omite. Si algo falla solo en el chat, revisa primero las variables de contexto.
5. `Prompt-Sofi.md` cita "Gotchas" (16, 18, 20, 21) y la sección "Tool compartida", que no están en el archivo.
6. El prompt usa una numeración vieja de casos ("Caso 3", "Caso 7", "Caso 40"…) que no coincide con los nombres actuales de las skills.
7. Hay contactos en conflicto (Cúcuta con número duplicado, Leonardo Solano) y diferencias entre el Excel y las skills en el correo de certificados y en la URL de PQR. Ver `references/contactos.md`.
7b. El cierre del ticket "[Sobres y liquidación]" (rama CUMPLIDO) dice 12 a 24 horas en `estado_manifiesto` y 24 a 48 en `guias_devueltas_recepcion`. Y `estado_manifiesto` dice que el sobre-anticipo "se redirige directo a la Embajadora Central, sin ejecutar tools", lo que contradice las instrucciones de `sobre_anticipo`.
8. El correo de Port Cargo `solicitudesanticipos@portcargo.com.co` (Excel, fila 26) no lo usa ninguna skill.
9. La URL del Portal del Conductor sigue pendiente de validación por OPL.

## Límites de la plataforma (obligatorios)

| Campo | Máximo | Uso al 2026-10-30 |
|---|---|---|
| Prompt principal (`Prompt-Sofi.md`) | **50.000 caracteres** | 49.981 contando `\r\n` · 49.556 con `\n` |
| Guardrails críticos (`Guardrails críticos.md`) | **3.000 caracteres** | 2.961 contando `\r\n` · 2.918 con `\n` |
| `instructions` de cada skill | **20.000 caracteres** | Máx. ~19.730 (`estado_manifiesto`, `guias_devueltas_recepcion`) |
| `description` de cada skill | **300 caracteres** (confirmado por el usuario el 2026-11-05; antes se creía 2.000) | Máx. 280 |
| `description` de cada tool | **~500 caracteres** (la plataforma cortó en el carácter 499 el 2026-11-05, aunque se había dicho 2.000) | `crear_ticket_jira` 458; `get_manifest_status` 416 |

Lo que no quepa en la descripción de una tool va en la descripción del parámetro que lo usa (ej. la línea "Correo de contacto" vive en el parámetro `descripcion`).

Los `.md` del prompt y de los Guardrails usan saltos de línea Windows (`\r\n`). Para no depender de cómo los cuente la plataforma, mantenlos bajo el límite **contando el `\r\n` como 2 caracteres**: `len(open(f, encoding="utf-8", newline="").read())`.

Se cuentan caracteres, no bytes: mide con `len(open(f, encoding="utf-8").read())`, o con `len(skill["instructions"])` en el export, contando los `\r\n` como vienen. Antes de proponer cualquier texto nuevo, mide cómo quedaría el total. `estado_manifiesto` y `guias_devueltas_recepcion` están a menos de 400 caracteres del tope: lo que se les agregue debe compensarse quitando texto duplicado. El prompt está casi lleno: lo que se agregue debe compensarse condensando otra parte, o ir dentro de la skill que lo usa. A los guardrails solo van reglas cortas que deban cumplirse en todos los casos.

## Cómo trabajar en este proyecto

- **Fuentes y precedencia**: prompt > skills vigentes (`data/skills_export.json`) > Excel. El Excel muestra la intención original y la cobertura de casos; las skills tienen las decisiones más recientes.
- **No inventes datos de negocio**: contactos, plazos, porcentajes, URLs y estados salen de las fuentes o no se dicen.
- **Cambios solo a pedido**: no edites el prompt, el export ni las skills del agente a menos que el usuario lo pida explícitamente. Si propones un cambio, muestra antes y después, y explica qué regla del prompt o qué caso del Excel lo justifica.
- **Secretos**: `data/agent_tools.json` trae el token de Authorization de n8n. No lo copies a ningún otro archivo ni a la conversación.
- Responde en español, que es el idioma del equipo y del agente.
