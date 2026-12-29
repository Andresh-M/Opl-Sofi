# escalamiento_general

✅ Activa · orden 37

> Problema o trámite del transportador con OPL que NINGUNA otra habilidad cubre, o algo de OPL que no le funciona (portal, enlace, correo devuelto). NO si el tema es de estado, pagos, anticipos, facturas, ajustes, documentos u ofertas: esas tienen su propia habilidad.

| | |
|---|---|
| **Tools asignadas** | [`crear_ticket_jira`](../tools/crear_ticket_jira.md), [`buscar_mtfo`](../tools/buscar_mtfo.md), [`consultar_tercero`](../tools/consultar_tercero.md) |
| **Knowledge bases** | — |

## Slots

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `numero_manifiesto` | string | No | Manifiesto del viaje con el problema, si aplica y el usuario lo tiene. |
| `placa` | string | No | Placa del vehículo, si el problema es de un viaje y no tiene el manifiesto. |
| `correo_transportador` | string | Sí | Correo para que el asesor le responda; se pide de último. |

## Ejemplos de enrutamiento

- No me abre el portal de OPL
- El enlace que me mandaron no funciona
- Nadie me responde en la agencia

## Instrucciones

# Caso sin habilidad propia
1. Asegúrate de entender el problema. Si no está claro, haz una pregunta.
2. Di que un asesor lo va a revisar y pide, uno por mensaje: el manifiesto o la placa (solo si el problema es de un viaje; si no lo tiene, sigue) y el correo.
3. Crea el caso:
   - summary: "[Escalamiento Sofi] {tema}"
   - numero_manifiesto: el que dio, o ""
   - descripcion: qué pidió, qué se intentó y qué falló. Última línea: "Correo de contacto: {correo}"
   - categoria: según el tema · prioridad: "3" · asignado: "SOFIA"
   - labels: "sofi-automatico", "escalamiento-general"
