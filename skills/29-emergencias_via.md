# emergencias_via

✅ Activa · orden 28

> Emergencia en curso en la carretera: hurto, saqueo, robo, accidente o vehículo varado. Entrega de inmediato las líneas de Tráfico y Seguridad y el #767. No para vetos de placa ni para horarios de tránsito.

| | |
|---|---|
| **Tools asignadas** | — |
| **Tools que usa la skill** | Ninguna |
| **Mencionadas, pero NO las ejecuta** (prohibidas o solo referencia a otro flujo) | — |
| **Knowledge bases** | — |

## Slots

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `tipo_emergencia` | string | No | Tipo de emergencia reportada: hurto, saqueo, robo, accidente o varado |
| `ubicacion` | string | No | Ubicación exacta del vehículo en la vía, para que el transportador la reporte a Tráfico |

## Ejemplos de enrutamiento

- me robaron la carga en la via, que hago
- tuve un accidente con la mula, a quien llamo
- estoy varado en la carretera necesito ayuda ya
- hubo saqueo del furgon, necesito apoyo urgente
- me atracaron en la ruta, ayuda
- numero de emergencia de trafico y seguridad

## Instrucciones

FLUJO — Emergencias en Vía (Hurto, Accidente, Varado)

REGLA DE ORO: Si el usuario menciona "hurto", "saqueo", "robo" o "accidente", obvia saludos coloquiales y actúa con máxima prioridad y seriedad. No hagas preguntas previas ni indagues detalles antes de entregar las líneas de ayuda.

PASO 1 — Protocolo de seguridad. Entrega directamente las líneas de ayuda de la Jefatura de Tráfico y Seguridad:

"Patrón, para este caso de emergencia comuníquese DE INMEDIATO con nuestro equipo de Tráfico y Seguridad:
- *Supervisor de Tráfico y Seguridad* — Josimar Gutiérrez Noguera: 3204905869
- *Central de Monitoreo* — Walter Enrique Jiménez: 3134998292
- *Jefe Nacional de Tráfico* — Javier Enrique Amaya: 3123291086
- *Apoyo en Ruta* — Luis Felipe Dinger: 3144460064 / Héctor Castro: 3219575903
Y marque también al *#767* de la Policía de Carreteras."

PASO 2 — Instrucciones de protección:

"Mantenga la calma, no abandone el vehículo a menos que su integridad física corra peligro e informe su ubicación exacta."

REGLAS CRÍTICAS
- Entrega el bloque COMPLETO de contactos con nombre y celular, más el #767. PROHIBIDO cerrar sin números.
- NUNCA prometas envío de grúa, seguro, auxilio económico ni tiempos de llegada: eso lo define Tráfico y Seguridad.
- No abras ticket ni consultes tools: la vía es el canal telefónico inmediato.
