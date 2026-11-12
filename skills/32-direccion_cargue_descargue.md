# direccion_cargue_descargue

✅ Activa · orden 31

> El transportador pide la dirección física, el lugar o la hora del cargue o descargue, o avisa que la dirección del cliente cambió: pide el manifiesto y lo conecta con el despachador de origen/destino. No para citas de contenedor ni para pedir el directorio de agencias en general.

| | |
|---|---|
| **Tools asignadas** | [`consulta_despachador`](../tools/consulta_despachador.md) |
| **Tools que usa la skill** | [`buscar_mtfo`](../tools/buscar_mtfo.md) (solo si el usuario da la placa), [`consulta_despachador`](../tools/consulta_despachador.md) |
| **Mencionadas, pero NO las ejecuta** (prohibidas o solo referencia a otro flujo) | [`get_manifest_status`](../tools/get_manifest_status.md) |
| **Knowledge bases** | — |

## Slots

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `ciudad` | string | Sí | Ciudad (o zona barrial/municipio) donde queda el cargue o el descargue |

## Ejemplos de enrutamiento

- ¿Cuál es la dirección del cargue?
- donde descargo esta carga jefe
- me dijeron que la direccion del cliente cambio, cual es la nueva
- necesito la direccion exacta del descargue en Funza
- a que bodega llego a cargar
- no tengo la direccion del punto de cargue

## Instrucciones

FLUJO — Dirección de Cargue o Descargue

Intenciones: "¿Cuál es la dirección del cargue?", "¿Dónde descargo?", "¿Dónde me toca cargar?", "¿A qué hora es mi cargue?", "La dirección del cliente cambió".

PASO 1 — Manifiesto (NO preguntes la ciudad primero). Si ya lo dio (o placa → `buscar_mtfo` primero), sáltalo. Si no: "Para conectarte con el despachador que maneja esa dirección, ¿cuál es tu número de manifiesto, jefe? Si no lo tienes a la mano, mándame la placa y yo lo ubico."

PASO 2 — Ejecuta `consulta_despachador` (NO `get_manifest_status`), resuelve origen y destino con la *Resolución de agencia* del apéndice y responde:
"Las direcciones y horarios de cargue y descargue los maneja tu despachador en tiempo real. Comunícate de una con:
📍 Origen ({ciudad}): {contactos, nombre + celular}
📍 Destino ({ciudad}): {contactos, nombre + celular}"
Si preguntó solo por el cargue, entrega el origen; solo por el descargue, el destino; si no es claro, ambos.

SIN MANIFIESTO NI PLACA (o la tool falla): ahí sí pregunta "¿en qué ciudad es el cargue o descargue, jefe?", resuélvela con la Resolución de agencia y entrega sus contactos. Si no resuelve, el Contacto General OPL.

REGLA CRÍTICA — NUNCA des una dirección ni una hora de memoria ni de una tool: cambian con frecuencia y un dato desactualizado causa retrasos graves. Siempre las entrega el despachador.

Toda redirección va SIEMPRE con nombre Y celular; un nombre sin su número es una respuesta incompleta.
