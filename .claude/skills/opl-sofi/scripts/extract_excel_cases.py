"""Convierte el Excel de la lluvia de ideas en references/casos-excel.md.

Uso:
    python extract_excel_cases.py [ruta_xlsx] [ruta_salida_md]

Por defecto lee "Copy of Call Center Multicanal dirigido al Transportador.xlsx"
en la raíz del proyecto y escribe references/casos-excel.md de esta skill.
El mapeo caso -> skill vive en MAPA_* abajo: actualízalo cuando se cree,
renombre o fusione una skill del agente.
"""
import os
import sys
import warnings

import openpyxl

warnings.filterwarnings("ignore")
SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROJECT = os.path.dirname(os.path.dirname(os.path.dirname(SKILL_DIR)))
XLSX = os.path.join(PROJECT, "Copy of Call Center Multicanal dirigido al Transportador.xlsx")
OUT = os.path.join(SKILL_DIR, "references", "casos-excel.md")

# fila de la hoja "LLUVIA DE IDEAS DE PREGUNTAS" -> skill(s) que la atienden
MAPA_LLUVIA = {
    2: "ajustes_pendientes", 3: "anticipo_fecha_soporte_ach", 4: "anticipo_no_recibido",
    5: "anticipo_descuento_valor_menor", 6: "sobre_anticipo", 7: "certificados_tributarios",
    8: "contenedores_citas", 9: "contenedores_citas", 10: "manifiesto_cumplimiento",
    11: "estado_manifiesto", 12: "documentos_viaje_solicitud", 13: "manifiesto_cumplimiento",
    14: "guias_devueltas_recepcion", 15: "documentos_perdidos", 16: "estado_factura_electronica",
    17: "facturacion_electronica_envio", 18: "facturacion_electronica_envio",
    19: "firma_digital_sobres", 20: "oferta_carga_nacional", 21: "oferta_carga_nacional",
    22: "oferta_carga_nacional", 23: "valor_facturar_manifiesto", 24: "cronograma_pagos",
    25: "estado_programacion_pagos", 26: "pagos_descuentos_prestamos", 27: "cronograma_pagos",
    28: "pendientes_pago", 29: "pagos_descuentos_prestamos", 30: "pagos_datos_bancarios",
    31: "pagos_descuentos_prestamos", 32: "polizas_trayecto", 33: "pqr_quejas",
    34: "vehiculos_equipos", 35: "carga_internacional", 36: "horarios_transito",
    37: "direccion_cargue_descargue", 38: "vetos_sanciones", 39: "contenedores_citas",
    40: "contenedores_citas", 41: "anticipo_fecha_soporte_ach", 42: "vehiculos_equipos",
    43: "consultar_numero_manifiesto", 44: "cronograma_pagos", 45: "anticipo_fecha_soporte_ach",
    46: "liquidacion_manifiesto", 47: "emergencias_via",
}

# fila de la hoja "Preguntas Iniciales Sofia,Yolan" -> skill(s)
MAPA_INICIALES = {
    3: "oferta_carga_nacional", 4: "oferta_carga_nacional", 5: "oferta_carga_nacional",
    6: "sobre_anticipo", 7: "direccion_cargue_descargue", 8: "horarios_transito",
    9: "manifiesto_cumplimiento", 10: "manifiesto_cumplimiento", 11: "anticipo_no_recibido",
    12: "ajustes_pendientes", 17: "estado_programacion_pagos", 18: "estado_manifiesto",
    19: "cronograma_pagos (descuento pronto pago) / pagos_descuentos_prestamos",
    20: "polizas_trayecto", 21: "valor_facturar_manifiesto", 22: "estado_factura_electronica",
    23: "facturacion_electronica_envio", 24: "estado_programacion_pagos", 25: "cronograma_pagos",
    26: "cronograma_pagos", 27: "anticipo_fecha_soporte_ach (ciclo ACH)",
    28: "pagos_descuentos_prestamos", 29: "pagos_descuentos_prestamos",
    30: "pagos_descuentos_prestamos", 31: "pagos_descuentos_prestamos",
    32: "anticipo_descuento_valor_menor (si es anticipo) / pagos_descuentos_prestamos (si es saldo)",
    33: "anticipo_fecha_soporte_ach (anticipo) / pagos_descuentos_prestamos (saldo)",
    34: "estado_programacion_pagos / directorio_agencias", 35: "pagos_descuentos_prestamos",
    36: "certificados_tributarios", 37: "certificados_tributarios (referencia comercial)",
    41: "guias_devueltas_recepcion", 42: "manifiesto_cumplimiento", 43: "certificados_tributarios",
    44: "estado_factura_electronica",
}

COLS = {  # columna del Excel -> etiqueta
    "B": "Tema", "D": "Quién pregunta", "E": "Acción de la IA", "F": "Funcionario OPL",
    "G": "Flujo e historia", "H": "Observaciones", "I": "Preguntas al desarrollador",
    "J": "Interacciones", "K": "Sugerencia", "L": "Archivo fuente", "M": "Tipo de respuesta",
    "N": "Criticidad", "A": "Estado de revisión",
}


def clean(v):
    return " ".join(str(v).split()) if v not in (None, "") else ""


def main():
    xlsx = sys.argv[1] if len(sys.argv) > 1 else XLSX
    out = sys.argv[2] if len(sys.argv) > 2 else OUT
    wb = openpyxl.load_workbook(xlsx, data_only=True)
    lines = [
        "# Casos del Excel — lluvia de ideas de preguntas",
        "",
        "Generado por `scripts/extract_excel_cases.py` desde el Excel del proyecto. No lo edites a mano: "
        "cambia el Excel o el mapeo del script y regenéralo.",
        "",
        "El Excel es de julio de 2026 y es el **mapa de casos que el agente debe cubrir** y la intención "
        "original del negocio. Cuando contradice una skill actual del agente, la skill es la versión "
        "vigente (es más reciente). Los teléfonos y correos del Excel pueden estar desactualizados: "
        "compáralos con references/contactos.md.",
        "",
        "## Índice",
        "",
        "| Fila | Tema | Pregunta (resumen) | Skill |",
        "|---|---|---|---|",
    ]
    ws = wb["LLUVIA DE IDEAS DE PREGUNTAS"]
    detalle = []
    for r in range(2, ws.max_row + 1):
        pregunta = clean(ws[f"C{r}"].value)
        if not pregunta:
            continue
        skill = MAPA_LLUVIA.get(r, "**SIN SKILL — revisar**")
        lines.append(f"| {r} | {clean(ws[f'B{r}'].value)} | {pregunta[:90]}{'…' if len(pregunta) > 90 else ''} | `{skill}` |")
        detalle.append(f"### Fila {r} → `{skill}`")
        detalle.append("")
        detalle.append(f"**Pregunta:** {pregunta}")
        detalle.append("")
        for col, label in COLS.items():
            val = clean(ws[f"{col}{r}"].value)
            if val:
                detalle.append(f"- **{label}:** {val}")
        detalle.append("")
    lines += ["", "## Detalle por caso", ""] + detalle

    ws = wb["Preguntas Iniciales Sofia,Yolan"]
    lines += ["## Hoja «Preguntas Iniciales» (levantamiento previo)", "",
              "| Fila | Quién | Pregunta | Fuente indicada | Skill |", "|---|---|---|---|---|"]
    quien = ""
    for r in range(2, ws.max_row + 1):
        d, e = clean(ws[f"D{r}"].value), clean(ws[f"E{r}"].value)
        if not d:
            continue
        if not d[0].isdigit() and r not in MAPA_INICIALES:
            quien = d
            continue
        lines.append(f"| {r} | {quien} | {d} | {e} | `{MAPA_INICIALES.get(r, 'SIN SKILL — revisar')}` |")

    ws = wb["Hoja2"]
    lines += ["", "## Novedades a medir (Hoja2)", ""]
    lines += [f"- {clean(ws[f'F{r}'].value)}" for r in range(7, ws.max_row + 1) if clean(ws[f"F{r}"].value)]

    ws = wb["Drive, Contactos"]
    lines += ["", "## Drives y responsables (hoja «Drive, Contactos»)", "",
              "| Proceso | Responsable | Columnas necesarias |", "|---|---|---|"]
    for r in range(3, 11):
        a = clean(ws[f"A{r}"].value)
        if a:
            lines.append(f"| {a} | {clean(ws[f'C{r}'].value)} | {clean(ws[f'D{r}'].value)} |")
    lines.append("")
    lines.append("Los links de los drives están en el Excel; no se copian aquí ni a las skills "
                 "(Sofi no tiene acceso a Drive: los datos llegan por las tools de n8n).")

    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines).rstrip() + "\n")
    print(f"ok -> {out}")


if __name__ == "__main__":
    main()
