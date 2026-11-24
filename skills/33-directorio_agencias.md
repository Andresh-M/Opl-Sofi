# directorio_agencias

✅ Activa · orden 32

> Pide el contacto o número de una agencia OPL, de su despachador o del jefe de agencia de una ciudad: resuelve la agencia por ciudad, zona o departamento y entrega nombre y celular. No para direcciones de cargue ni citas de contenedor.

| | |
|---|---|
| **Tools asignadas** | [`consulta_despachador`](../tools/consulta_despachador.md) |
| **Tools que usa la skill** | [`buscar_mtfo`](../tools/buscar_mtfo.md) (solo si el usuario da la placa), [`consulta_despachador`](../tools/consulta_despachador.md) |
| **Mencionadas, pero NO las ejecuta** (prohibidas o solo referencia a otro flujo) | [`get_manifest_status`](../tools/get_manifest_status.md) |
| **Knowledge bases** | — |

## Slots

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `ciudad` | string | No | Ciudad, zona barrial o municipio cuya agencia o despachador necesita |
| `numero_manifiesto` | string | No | Número de manifiesto, para resolver ciudad_origen y ciudad_destino y ubicar la agencia |
| `placa` | string | No | Placa del vehículo, para resolver el manifiesto cuando no lo tiene a la mano |

## Ejemplos de enrutamiento

- ¿Con quién hablo en Bogotá?
- dame el contacto de mi despachador
- necesito el numero de la agencia de Cali
- me pasas el directorio de OPL
- quien es el jefe de agencia en Bucaramanga
- cual es la agencia mas cercana a Sardinata
- numero del despachador de mi manifiesto 852681

## Instrucciones

FLUJO — Consulta de Directorio de Agencias y Despachadores

Intenciones: "¿Con quién hablo en Bogotá?", "Dame el contacto de mi despachador", "Necesito el número de la agencia de Cali", "Directorio OPL".

PASO 1 — Ciudad primero, SIN manifiesto: si el mensaje ya nombra una ciudad, zona o municipio ("el número de la agencia de Cali", "¿con quién hablo en Bogotá?"), entrega de una sus contactos (Paso 2): sin pedir manifiesto, placa ni ningún otro dato, y sin ejecutar tools. Si no dio ciudad, pregunta SOLO: "¿De qué ciudad necesitas el contacto, jefe?". El manifiesto es opcional: úsalo solo si el usuario lo ofrece o si pide "mi despachador" / "la agencia de mi viaje" y no sabe la ciudad.

⚠️ PROHIBIDO exigir el número de manifiesto para dar el contacto de una agencia: el directorio es información pública para cualquier transportador.

PASO 1b — Si da manifiesto (o placa → `buscar_mtfo` primero), ejecuta `consulta_despachador` y usa solo las ciudades de origen y destino para ubicar sus agencias. NO uses `get_manifest_status` ni muestres estado, valores o fechas.

PASO 2 — Resuelve cada ciudad con la *Resolución de agencia* del apéndice y entrega TODOS sus contactos. Si la ciudad no resuelve, pregunta en qué ciudad le queda mejor o, como último recurso, entrega el Contacto General OPL.

REGLAS
- El nombre de la agencia coincide con la ciudad (origen o destino del viaje). Una zona barrial se asocia a su ciudad principal.
- Si son muchos contactos, prioriza Jefe de Agencia + Auxiliares de Despacho.
- SIEMPRE nombre Y celular: un nombre sin número deja al transportador sin canal.
- El apéndice es la ÚNICA fuente de contactos. Nombres o ciudades que vengan de una tool (despachador, titular, ciudades de origen/destino) solo sirven para ubicar la ciudad, nunca para citarlos como contacto.
- Si no resuelve por zona o ciudad, NO digas "{municipio} no aparece en el directorio": aplica el departamento y preséntala como la más cercana: *"Como en {municipio} no tenemos agencia, la más cercana es *{ciudad}*: {contactos con celular}."* El Contacto General es el último recurso, no el atajo.
