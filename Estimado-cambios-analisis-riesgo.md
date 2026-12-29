# Estimado: cambios del análisis de riesgo en Sofi

**Fuente:** `SOFI_Analisis_Riesgo_Preguntas_v2 (2).xlsx`, hoja "Las 46 preguntas". La columna T explica el riesgo y la columna V dice cómo debería responder Sofi.
**Fecha:** 2026-12-29
**Alcance:** cambios en el prompt, las skills y las tools de Sofi, y pruebas en la plataforma. El trabajo se hace con apoyo de IA.

## Resumen

| | Horas |
|---|---|
| Implementación en el agente (prompt, skills, tools y pruebas) | **18 – 28 h** |
| Cada ronda adicional de ajustes, si los insumos de OPL o Legal llegan por partes | +1 – 2 h |

No se incluyen las integraciones nuevas (CAVI, Tesorería, fecha de pago del anticipo, módulo de verificación) ni el trabajo de Legal y de OPL para definir textos y datos.

## Clasificación de los cambios

| Grupo | Filas | Dificultad |
|---|---|---|
| Ya están hechos o casi: solo hay que revisarlos | 4, 6, 18, 38 | Baja |
| Cambios de texto en una sola skill | 2, 7, 8, 9, 12, 14, 15, 17, 20, 21, 22, 30, 34, 35, 37, 39, 40, 41, 42, 46 | Baja a media |
| Reglas que afectan a varias skills: citar la fuente con fecha y hora, usar un plazo único, no prometer pagos | 2, 3, 10, 11, 16, 18, 19, 23, 25, 28, 29, 46 | Media a alta |
| Validar quién escribe: correo registrado enmascarado y viajes de la placa solo para su número registrado | 26, 29, 31, 43, 45 | Alta |
| Esperan el texto de Legal | 5, 13, 24, 27, 32, 33, 38, 44 | Bloqueadas |
| Esperan una integración o un dato de OPL | 3, 14, 19, 25, 47 (y "nivel 2" / "módulo de verificación" de la columna W) | Bloqueadas |

## Detalle del estimado

| # | Trabajo | Horas |
|---|---|---|
| 1 | Liberar espacio: el prompt va en ~49.600 de 50.000 caracteres y cuatro skills están entre 19.800 y 19.970 de 20.000 | 1 – 2 |
| 2 | Reglas globales: fuente con fecha y hora, plazo único y nada de promesas de pago | 2 – 3 |
| 3 | Correo registrado enmascarado y restricción por número registrado, con `consultar_tercero` | 3 – 5 |
| 4 | Unos 20 cambios de texto en skills | 2 – 3 |
| 5 | Emergencias en vía: texto fijo inmediato y aviso a Tráfico | 0,5 – 1 |
| 6 | Pruebas en la plataforma: conversaciones de prueba, revisión del log (qué skill atendió y qué tool llamó) y correcciones | 8 – 12 |
| 7 | Actualizar la documentación del repositorio | 0,5 |
| | **Total** | **18 – 28** |

La IA acelera sobre todo la redacción, la medición de caracteres y la sincronización entre archivos. Las pruebas en la plataforma son trabajo manual y ocupan casi la mitad del tiempo.

## Bloqueantes: hay que resolverlos antes de empezar o durante el trabajo

1. **Plazo único de respuesta.** Hoy Sofi promete 12–24 h en anticipos, 24–48 h en general y 48 h hábiles en soportes, y la fila 46 propone "10 a 20 horas". OPL debe definir el plazo que cada área cumple de verdad, y si es uno solo o uno por área.
2. **Textos de Legal** para las filas 5, 13, 24, 27, 32, 33, 38 y 44. La fila 27 está marcada como prioridad: quitar "8 a 15 días" y el porcentaje de descuento. Mientras Legal no responda, se puede retirar el texto riesgoso y dejar solo lo seguro (por ejemplo, los medios de pago).
3. **Contactos que faltan o hay que confirmar:**
   - la línea 24/7 de Tráfico y Seguridad (fila 47);
   - el equipo de Contenedores (fila 8);
   - Leonardo Solano, William Jaimes y Bayron Torres (filas 34, 35 y 42);
   - el número de PortCargo (fila 5).
4. **Hora de la consulta.** Para responder "según el sistema a [fecha y hora]", las tools de n8n deben devolver un campo con esa hora (por ejemplo `consultado_en`). Si no lo devuelven, Sofi no conoce la hora y puede inventarla. Son unos 30 minutos por tool en n8n y no están en el estimado.
5. **Aviso automático a Tráfico (fila 47).** En Jira hoy solo existen los responsables TATIANA, PORTCARGO y SOFIA. Para avisar a Tráfico hay que crear ese responsable o ese flujo en n8n.

## Dudas que hay que decidir con OPL

1. **Si no hay correo registrado:** `consultar_tercero` a veces no trae ninguno; ya pasó con un conductor real. Hay que decidir si Sofi pide un correo en el chat, si radica sin correo o si remite a una persona.
2. **Usuarios que no están registrados:** conductores nuevos, asistentes, contadores o empresas. La fila 43 dice que solo el número registrado puede ver los viajes de una placa. Hay que definir qué recibe el resto, porque Sofi podría dejar sin atención a usuarios legítimos.
3. **La seguridad no puede depender solo del prompt.** Sofi puede seguir la regla de enviar solo al correo registrado, pero un usuario insistente puede hacer que se equivoque. Para garantizarlo, n8n debe validar el correo contra el registro antes de crear el ticket o enviar el soporte. Ese trabajo no está en el estimado.
4. **Formato del correo:** la fila 26 lo muestra completo y las filas 29, 31 y 45 lo enmascaran ("terminado en [***]"). Hay que elegir uno.
5. **Contradicciones dentro del Excel:**
   - Fila 2: la columna V dice que no se da información si el manifiesto no aparece en el Drive; la columna T dice "según el registro de Ajustes".
   - Fila 3: la segunda respuesta ("el pago fue realizado el dd/mm/yyyy") necesita una integración que no existe.
   - Fila 21: la columna T remite a Comercial y la columna V al despachador.
   - Fila 36: la columna T pide "nivel 1 estricto" y la columna V pide el manifiesto para dar los contactos de los despachadores.
6. **Qué significa PENDIENTE** (afecta la fila 28). Sigue abierto: hoy `estado_manifiesto` remite a la agencia y `pendientes_pago` a Tatiana.

## Riesgos que hay que tener en cuenta

- **Modelo.** Si se cambia gpt-4.1-mini por otro modelo (se evaluó gpt-5-mini), habría que repetir buena parte de las pruebas. Conviene decidirlo antes de empezar.
- **Versión de partida.** Hay cambios locales que todavía no se han subido a la plataforma. Hay que subirlos primero para que las pruebas se hagan sobre la versión correcta.
- **Router.** Cambiar descriptions o ejemplos puede mover preguntas a otra skill. Cada ajuste de ruteo necesita pruebas de regresión.
- **Límite de la tool.** La description de `crear_ticket_jira` mide ~1.037 caracteres y la plataforma corta cerca de 500. Si las reglas nuevas tocan los tickets, hay que condensarla primero.

## Orden recomendado

1. **Lo que no depende de nadie:** liberar espacio, cambios de texto, quitar las promesas de pago y el texto de emergencias con los números que ya existen.
2. **Con las decisiones de OPL:** plazo único, correo registrado y restricción por número.
3. **Cuando lleguen los textos de Legal y las integraciones:** el resto de las filas bloqueadas.
