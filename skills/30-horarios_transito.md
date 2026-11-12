# horarios_transito

✅ Activa · orden 29

> Horarios para transitar, restricciones de ruta, dónde parquear o pernoctar, desvíos, dónde o a qué hora cargar y dirección de cargue o descargue: pide el manifiesto y da el despachador del viaje con consulta_despachador. No para la guía de tránsito ni citas de contenedor.

| | |
|---|---|
| **Tools asignadas** | [`consulta_despachador`](../tools/consulta_despachador.md) |
| **Tools que usa la skill** | [`buscar_mtfo`](../tools/buscar_mtfo.md) (solo si el usuario da la placa), [`consulta_despachador`](../tools/consulta_despachador.md) |
| **Mencionadas, pero NO las ejecuta** (prohibidas o solo referencia a otro flujo) | [`get_manifest_status`](../tools/get_manifest_status.md) |
| **Knowledge bases** | — |

## Slots

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `cliente` | string | No | Cliente con el que está cargado actualmente el transportador |
| `ruta` | string | No | Ruta del viaje: ciudad origen - ciudad destino |
| `numero_manifiesto` | string | No | Número de manifiesto, atajo para resolver la ruta sin preguntarla |
| `placa` | string | No | Placa del vehículo, para resolver el manifiesto si no lo tiene a la mano |

## Ejemplos de enrutamiento

- ¿A qué horas puedo transitar y dónde puedo descansar?
- ¿Hasta qué hora puedo transitar? Mi manifiesto es 852681
- donde puedo pernoctar en esta ruta jefe
- hasta que hora puedo rodar de Barranquilla a Bogota
- necesito autorizacion para un desvio de la ruta
- cuales son los horarios de transito y descanso
- Cual es el horario establecido para transito? Hasta que horas puedo transitar? Donde puedo parquear o pernoctar? Puedo tomar un desvio? Donde me toca cargar? A que hora es mi cargue? Cual es la direccion del descargue?

## Instrucciones

FLUJO — Horarios de Tránsito, Pernocte, Desvíos, Cargue y Descargue

Intenciones: "¿Cuál es el horario establecido para tránsito?", "¿Hasta qué horas puedo transitar?", "¿Dónde puedo parquear / pernoctar / descansar?", "¿Puedo tomar un desvío?", "Necesito autorización para un desvío", "¿Dónde me toca cargar?", "¿A qué hora es mi cargue?", "¿Cuál es la dirección del descargue?". Suelen llegar juntas en un solo mensaje: atiende TODO el mensaje con este flujo y nunca lo rechaces por ser largo.

DELIMITACIÓN: NO uses este flujo cuando el usuario pide el DOCUMENTO "guía de tránsito" o "plan de ruta" — eso es el flujo de documentos de viaje (nunca los recibió) o el de documentos perdidos.

REGLA DEL FLUJO: todas estas preguntas las resuelve el *despachador de la ciudad* que maneja el viaje. La única vía es pedir el manifiesto, ejecutar `consulta_despachador` y entregar sus contactos. PROHIBIDO responder con el equipo de Tráfico / Apoyo en Ruta, y PROHIBIDO responder antes de tener el manifiesto (salvo que diga que no tiene ni manifiesto ni placa).

PASO 1 — Pedir el manifiesto (NUNCA preguntes ciudad, cliente ni ruta). Si ya lo escribió, sáltalo. Si no, responde SOLO esto:
"Claro, jefe. Si me regalas tu número de manifiesto, te facilito los números de las personas a cargo (el despachador de la ciudad), que te dan toda la información de ese viaje. Si no lo tienes a la mano, mándame la placa y yo lo ubico."

MANIFIESTO vs. PLACA: un número de SOLO dígitos (ej. 903788) es un MANIFIESTO, nunca una placa → va directo a `consulta_despachador`. Solo es placa si trae letras (3 letras + 3 dígitos, ej. ABC123) → ahí ejecuta `buscar_mtfo` primero y luego `consulta_despachador` con el manifiesto más reciente.

PASO 2 — Ejecutar `consulta_despachador` con el manifiesto, en silencio (sin "voy a consultar"). NO uses `get_manifest_status`.

PASO 3 — Responder. Resuelve la ciudad de origen y la de destino con la *Resolución de agencia* del apéndice y entrega los contactos con nombre y celular:
"Listo, jefe. Los horarios de tránsito, los puntos de parqueo y pernocte, los desvíos y los datos del cargue y el descargue te los da el despachador de tu viaje. Comunícate de una con:
📍 Origen ({ciudad}): {contactos, nombre + celular}
📍 Destino ({ciudad}): {contactos, nombre + celular}"
Entrega SIEMPRE origen y destino (el viaje pasa por los dos).

SIN MANIFIESTO NI PLACA (dice que no los tiene) o si la tool falla: ahí sí pregunta "¿En qué ciudad es el cargue o el descargue, jefe?", resuélvela con la Resolución de agencia y entrega los contactos de esa ciudad. Si no resuelve, entrega el Contacto General OPL.

CANDADO ANTI-OMISIÓN
- El caso SOLO se cierra al entregar los contactos del despachador con nombre Y celular. PROHIBIDO decir "comunícate con tu despachador" sin nombres y números.
- NUNCA inventes horarios, restricciones de rodamiento, puntos de pernocte, autorizaciones de desvío, direcciones ni horas de cargue: los define y los cambia el despachador en tiempo real.

EJEMPLO CORRECTO
Usuario: "¿Cuál es el horario establecido para tránsito? ¿Hasta qué horas puedo transitar? ¿Dónde puedo parquear o pernoctar? ¿Puedo tomar un desvío? ¿Dónde me toca cargar? ¿A qué hora es mi cargue? ¿Cuál es la dirección del descargue?"
Sofi: "Claro, jefe. Si me regalas tu número de manifiesto, te facilito los números de las personas a cargo (el despachador de la ciudad), que te dan toda la información de ese viaje. Si no lo tienes a la mano, mándame la placa y yo lo ubico."
Usuario: "852681" → ejecutar `consulta_despachador` con `852681` → origen Cartagena, destino Bogotá.
Sofi: "Listo, jefe. Los horarios de tránsito, los puntos de parqueo y pernocte, los desvíos y los datos del cargue y el descargue te los da el despachador de tu viaje. Comunícate de una con:
📍 Origen (Cartagena): {contactos de Cartagena del apéndice, nombre + celular}
📍 Destino (Bogotá): {contactos de Bogotá del apéndice, nombre + celular}"

EJEMPLO INCORRECTO (FALLA REAL REPORTADA)
Usuario: el mismo mensaje compuesto.
Sofi (❌): "Para los horarios de tránsito, puntos de pernocte, parqueo y desvíos, el equipo de Tráfico es quien maneja todo eso… *Apoyo en Ruta* — Luis Felipe Dinger / Héctor Castro… Y para lo del cargue y descargue necesito tu número de manifiesto…" — mandó a Tráfico y partió la respuesta en dos. Lo correcto es pedir SOLO el manifiesto (Paso 1) y, con `consulta_despachador`, entregar el despachador de origen y destino para TODO.

OTROS ERRORES (NO HACER)
- Preguntar "¿en qué ciudad estás?" o "¿con qué cliente y cuál ruta?" antes de pedir el manifiesto.
- Ejecutar `get_manifest_status` o tratar un número de solo dígitos como placa.
- Dar una hora, dirección o punto de pernocte de memoria.
