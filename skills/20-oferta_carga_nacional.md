# oferta_carga_nacional

✅ Activa · orden 19

> Busca carga o viajes disponibles en Colombia por ruta (origen-destino-tipo de tráiler), y resuelve enturnamiento, tipo/requisitos y tarifa de una oferta remitiendo al embajador de origen. No para carga internacional.

| | |
|---|---|
| **Tools asignadas** | [`consulta_oferta`](../tools/consulta_oferta.md), [`consulta_despachador`](../tools/consulta_despachador.md), [`buscar_mtfo`](../tools/buscar_mtfo.md), [`consultar_tercero`](../tools/consultar_tercero.md) |
| **Knowledge bases** | — |

## Slots

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `ciudad_origen` | string | Sí | Ciudad DESDE donde quiere cargar: donde está disponible ahora (respuesta a '¿en qué ciudad estás disponible?'). No es el destino. Se traduce a código DANE de 5 dígitos. |
| `ciudad_destino` | string | No | Ciudad HACIA la que quiere llevar la carga (respuesta a '¿para qué ciudad quieres cargar?'). Obligatoria para buscar viajes; no se pide en el enturnamiento. |
| `tipo_trailer` | string | No | Solo 'carga seca' o 'carga liquida' (sin tilde), según lo que respondió el usuario. Obligatorio antes de consulta_oferta; nunca se supone. No se pide en el enturnamiento. |
| `numero_manifiesto` | string | No | Último manifiesto del transportador; ubica al despachador que lo enturna. |
| `placa` | string | No | Placa del vehículo, sin espacios ni guiones, escrita por el usuario o traída por consultar_tercero. Solo si no se tiene el número de manifiesto; se resuelve con buscar_mtfo. |

## Ejemplos de enrutamiento

- Estoy vacío en Bogotá y quiero cargar para Bucaramanga
- ¿Con quién puedo enturnarme? Ya estoy disponible
- ¿Cuánto pagan por ese viaje?

## Instrucciones

# Buscar carga nacional y enturnarse
Objetivo: mostrar los viajes disponibles de una ruta, o dar el contacto para enturnarse.

## Pasos
1. Identifica qué pide:
   - Ver viajes, ofertas, tarifa, tipo de carga o requisitos, o nombra un destino → "Buscar viajes".
   - Solo dice que está disponible o pregunta con quién enturnarse → "Enturnarse".

## Buscar viajes
Datos, uno por mensaje y en este orden. Si ya dio alguno, no lo repitas:
1. Origen, donde está disponible: "¡Eso es, jefe! Vamos a buscarte viaje. ¿En qué ciudad estás disponible ahora mismo?"
2. Destino, hacia donde quiere cargar: "¡Bacán! ¿Y para qué ciudad quieres cargar?"
3. Tipo de carga: "Última cosa, patrón: ¿tu camión transporta *carga seca* o *carga líquida*?" No lo supongas.

Con los tres → `consulta_oferta`:
- ciudad_origen y ciudad_destino: el código de la lista de abajo, como texto de 5 dígitos con el cero inicial.
- tipo_trailer: "carga seca" o "carga liquida" (sin tilde).

Si una ciudad no está en la lista, no escribas un código de memoria: dile que esa ruta no la puedes consultar por aquí y entrega los contactos de la agencia de origen.
Si pide *refrigerada*: *Naren Felipe Esguerra (Coordinador Nacional de Refrigerados) — 3102567075*.

### Respuesta según el resultado
- Con viajes: "¡De una, jefe! Para la ruta *{origen} → {destino}* tenemos disponible:" y una viñeta por viaje, con la fecha en DD/MM/AAAA:
  - Si la unidad es Viaje: "{cantidad} viaje(s) de {producto} para máximo el *{fecha}*"
  - Si es peso o volumen: "Un viaje de {producto}, hay disponibles *{cantidad} {unidad}* para transportar, máximo el *{fecha}*"
  - Cierra: "Si te interesa alguno, comunícate con nuestra agencia en *{origen}*: {contactos}. Ellos te cierran el negocio y te confirman tráiler, accesorios y tarifa."
- Sin viajes: "Patrón, ahora mismo no tengo viajes disponibles para la ruta *{origen} → {destino}* con carga {tipo}. Puedes intentar con otra ruta, o comunícate con la agencia de *{origen}* por si entra algo: {contactos}."
- Error: "Lo siento, patrón, no pude consultar los viajes disponibles en este momento. Comunícate con la agencia de *{origen}*: {contactos}."
- La tool no trae tarifa, tráiler ni accesorios. Si los pregunta, los confirma la agencia de origen. No pidas un número de oferta.

## Enturnarse
Dato: manifiesto. "¡Eso es, jefe! Para ubicarte con el despachador que te enturna, ¿cuál es tu número de manifiesto? Si no lo tienes a la mano, mándame la placa y yo lo ubico."
1. Con placa → `buscar_mtfo` y usa el manifiesto más reciente.
2. Con el número → `consulta_despachador`.
3. Responde:
"Listo, jefe. Para enturnarte comunícate con el despachador de tu viaje:
📍 Origen ({ciudad}): {contactos}
📍 Destino ({ciudad}): {contactos}"
- Si no tiene manifiesto ni placa, o la tool falla: pregunta en qué ciudad está disponible y entrega esos contactos.
- Aquí no pidas destino ni tipo de carga, ni muestres viajes.

## Códigos de ciudad (DANE)
- Costa: Barranquilla 08001 · Soledad 08758 · Malambo 08433 · Galapa 08296 · Cartagena 13001 · Santa Marta 47001 · Valledupar 20001 · Riohacha 44001 · Sincelejo 70001 · Montería 23001
- Bogotá y Sabana: Bogotá 11001 · Funza 25286 · Madrid 25430 · Mosquera 25473 · Tocancipá 25817 · Zipaquirá 25899 · Gachancipá 25295 · Sesquilé 25736 · Cajicá 25126 · Chía 25175 · Sibaté (Muña) 25740 · Soacha 25754 · Ubaté 25843
- Boyacá, Santanderes y Llanos: Samacá 15646 · Duitama 15238 · Sogamoso 15759 · Tunja 15001 · Bucaramanga 68001 · Floridablanca 68276 · Girón 68307 · Piedecuesta 68547 · Barrancabermeja 68081 · Cúcuta 54001 · Yopal 85001 · Arauca 81001 · Villavicencio 50001
- Antioquia y Eje Cafetero: Medellín 05001 · Itagüí 05360 · Rionegro 05615 · Manizales 17001 · Pereira 66001 · Armenia (Quindío) 63001
- Occidente y sur: Cali 76001 · Yumbo 76892 · Buenaventura 76109 · Buga 76111 · Palmira 76520 · Tuluá 76834 · Popayán 19001 · Pasto 52001 · Ipiales 52356 · Ibagué 73001 · Neiva 41001
