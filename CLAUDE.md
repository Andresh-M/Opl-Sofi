# OPL Agente Sofi

Fuentes de **Sofi**, el agente de WhatsApp (gpt-4.1-mini) que atiende a los transportadores de OPL Carga. Este repo es la copia de trabajo: los cambios se suben a mano a la plataforma de agentes. Las reglas de negocio, las 35 skills, las tools, los contactos y los límites de caracteres están en la skill `opl-sofi`: cárgala antes de tocar el prompt, una skill o una tool.

Responde en español. Haz commit solo cuando el usuario lo pida.

## Fuentes de verdad y cómo editar

- `data/skills_export.json` manda. Cada `skills/NN-nombre.md` repite el `description`, los `routingExamples` y las `instructions` de una skill: **edita los dos en el mismo cambio** y deja el `.md` idéntico al export.
- Las `instructions` del export usan `\r\n`; `Prompt-Sofi.md` usa `\n`. Edita con un script de Python que lea y escriba con `newline=''`, reemplace texto exacto (falla si no hay exactamente una coincidencia) y mida la longitud antes de escribir. Corre siempre un dry-run antes de `--write`.
- `data/agent_tools.json` está en `.gitignore` y trae el token de n8n: edítalo con reemplazos puntuales y nunca muestres su contenido.
- Mide caracteres antes de proponer texto. Límites: prompt 50.000 (mídelo también contando `\n` como `\r\n`), instrucciones de skill 20.000, description de skill 300, description de tool ~500.

## Cómo se comporta la plataforma (aprendido en pruebas reales)

- **El router elige la skill solo con `description` + `routingExamples`.** No lee las instrucciones ni, al parecer, el historial: "de esos 5 manifiestos" llega sin el listado previo.
- **Un mensaje corto ("sí", "919134") no cambia de skill**: la conversación se queda en la última. Una skill que no puede resolver la pregunta produce un bucle.
- **Las tools están disponibles para todo el agente**, aunque el campo `tools` de la skill esté vacío. Una skill que dice "sin tools" hace que el modelo no se atreva a consultar.
- **Las exclusiones en una description ("NO para saldos…") pueden atraer esas preguntas en vez de alejarlas.** Cubre una intención con texto positivo en la skill dueña y con ejemplos variados, no con la frase exacta de una prueba.
- **Escribir la frase prohibida la refuerza**: Sofi repetía "uno por uno" porque las reglas lo nombraban. Describe la conducta correcta.
- Antes de corregir una skill por una falla, averigua **qué skill atendió cada turno** (etiquetas "Skill:" y "Tool llamada" del log). Si el router eligió mal, la corrección va en descriptions y ejemplos, no en instrucciones.

## Estado al 2026-11-24

**Sin subir a la plataforma ni commitear** (todo en local): Reglas Globales 8 (celular de pagos 3102571225), 9 (varios manifiestos agrupados por estado) y 10 (PRELIQUIDADO) del prompt; la skill nueva `pagos_varios_manifiestos` (`skills/35-…`); y cambios en `anticipo_no_recibido`, `liquidacion_manifiesto`, `pendientes_pago`, `pagos_descuentos_prestamos`, `estado_manifiesto`, `consultar_numero_manifiesto`, `cronograma_pagos`, `guias_devueltas_recepcion`, `directorio_agencias` y la tool `crear_ticket_jira`. Revisa `git diff` antes de subir.

Decisiones vigentes:
- **Anticipo no recibido** → `asignado: "PORTCARGO"` + label `portcargo` en todas sus ramas.
- **CUMPLIDO o PRELIQUIDADO + pregunta de pago/soporte/fecha** → "todavía no está listo para pago" y tarea **obligatoria** a TATIANA ("[Sobres y liquidación]" o "[Preliquidado]"). PRELIQUIDADO = titular persona natural con cuenta de cobro ya generada; nunca "falta cumplir".
- **Varios manifiestos o placa** (pago, liquidar, soporte, estado) → skill `pagos_varios_manifiestos`: una `buscar_mtfo`, un mensaje agrupado por estado, sin saldos de no liquidados. La SOLICITUD solo cambia lo que se dice de los LIQUIDADO. Máximo dos tareas con un correo: 4A a TATIANA (todos los CUMPLIDO y PRELIQUIDADO) y 4B a SOFIA (soportes de LIQUIDADOS con fecha de pago). `pendientes_pago` quedó para UN manifiesto: sus ejemplos con placa pasaron a esta skill.
- **Estado de cuenta** → cédula, placa y correo; sin manifiesto; tarea a SOFIA (`pagos_descuentos_prestamos`, rama B).
- **Directorio de agencias** → con la ciudad basta; el manifiesto es opcional.
- `estado_programacion_pagos` **está eliminada en la plataforma**; en el export sigue inactiva. Sus preguntas ("¿cuándo me pagan?") las cubren `estado_manifiesto` (uno) y `pagos_varios_manifiestos` (varios).

Pendientes abiertos (no los resuelvas sin preguntar):
- **Significado de PENDIENTE.** `estado_manifiesto` manda a la agencia (falta el cumplido); `pendientes_pago` manda a Tatiana diciendo "falta firma, cuenta de cobro o factura". Según el Excel, el destino depende de la pregunta (estado → agencia, fila 11; pago → Embajador Central, fila 25) y PENDIENTE siempre significa "falta el cumplido". Falta confirmarlo con el negocio.
- En `pagos_varios_manifiestos`, PENDIENTE sigue con el contacto de Tatiana y EN TRÁNSITO sin contacto (sin Nelson ni agencia) hasta resolver lo anterior.
- Con dos tareas en el mismo turno, verificar que n8n no rechace la segunda por duplicado (mismo correo). Si Jira necesita buscar cada manifiesto, una tarea agrupada solo indexa el primero en `numero_manifiesto`.
- **Description de `crear_ticket_jira`** mide ~1.037 caracteres y la plataforma corta en ~500: hay que condensarla o pasar reglas a los parámetros.
- **Validación en n8n** propuesta: rechazar (HTTP 200, `ok: false`, sin `key`) los tickets de `categoria: "anticipos"` sin manifiesto numérico. Sin implementar. `numero_manifiesto` puede llevar `CC-…` o `FE-…` en otras skills.
- La Regla Global 7 permite dejar vacío "un dato que el usuario no tiene", incluido el manifiesto: es otra vía de tickets sin manifiesto.
- **Sin espacio**: el prompt (~49.500) y `liquidacion_manifiesto`, `pendientes_pago`, `estado_manifiesto` y `guias_devueltas_recepcion` (~19.800–19.970). Antes de agregarles algo, libera texto; los bloques de "varios manifiestos" copiados en `pendientes_pago`, `consultar_numero_manifiesto` y `cronograma_pagos` sobran ahora que existe `pagos_varios_manifiestos`.
