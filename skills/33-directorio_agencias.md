# directorio_agencias

✅ Activa · orden 32

> Pide el contacto o número de una agencia OPL, de su despachador o del jefe de agencia de una ciudad: resuelve la agencia por ciudad, zona o departamento y entrega nombre y celular. No para direcciones de cargue ni citas de contenedor.

| | |
|---|---|
| **Tools asignadas** | [`consulta_despachador`](../tools/consulta_despachador.md), [`buscar_mtfo`](../tools/buscar_mtfo.md), [`consultar_tercero`](../tools/consultar_tercero.md) |
| **Knowledge bases** | — |

## Slots

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `ciudad` | string | No | Ciudad, zona barrial o municipio cuya agencia o despachador necesita |
| `numero_manifiesto` | string | No | Número de manifiesto, para resolver ciudad_origen y ciudad_destino y ubicar la agencia |
| `placa` | string | No | Placa del vehículo, sin espacios ni guiones, escrita por el usuario o traída por consultar_tercero. Solo si no se tiene el número de manifiesto; se resuelve con buscar_mtfo. |

## Ejemplos de enrutamiento

- Necesito el número de la agencia de Cali
- ¿Cuál es la agencia más cercana a Sardinata?
- Dame el contacto de mi despachador

## Instrucciones

# Contacto de una agencia
Objetivo: entregar nombre y celular de la agencia que necesita.

## Datos necesarios
- Ciudad: "¿De qué ciudad necesitas el contacto, jefe?" Con la ciudad basta: no pidas manifiesto ni placa.
- Solo si pide "mi despachador" o "la agencia de mi viaje" y no sabe la ciudad, usa el manifiesto.

## Pasos
1. Con la ciudad, resuelve la agencia en el directorio, sin tools.
2. Con manifiesto → `consulta_despachador`. Con placa → `buscar_mtfo` primero. Usa solo las ciudades de origen y destino.

## Respuesta
- Todos los contactos de la agencia. Si son muchos, primero el Jefe de Agencia y los Auxiliares de Despacho.
- Municipio sin agencia: "Como en {municipio} no tenemos agencia, la más cercana es *{ciudad}*: {contactos}."
- No resuelve: pregunta qué ciudad le queda mejor. Último recurso: *Carmen Sofía Guerrero (Servicio al Transportador) — 3102571225*.
