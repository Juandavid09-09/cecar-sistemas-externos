from flask import Flask, Response, jsonify, request

app = Flask(__name__)

ESTUDIANTES = {
    "2026001": {
        "codigo": "2026001",
        "nombre": "Mateo López García",
        "programa": "SIS",
        "estado": "ACTIVO",
    },
    "2026002": {
        "codigo": "2026002",
        "nombre": "Juliana Pérez",
        "programa": "SIS",
        "estado": "ACTIVO",
    },
}

PROGRAMAS = {
    "SIS": "Ingeniería de Sistemas",
    "DER": "Derecho",
    "PSI": "Psicología",
    "ADM": "Administración de Empresas",
}

TUTORES = {
    "SIS": [
        {"codigo": "TUT-SIS-01", "nombre": "Laura Martínez", "area": "Arquitectura de Software"},
        {"codigo": "TUT-SIS-02", "nombre": "Jorge Paternina", "area": "Bases de Datos"},
    ],
    "DER": [{"codigo": "TUT-DER-01", "nombre": "Carlos Pérez", "area": "Derecho Civil"}],
    "PSI": [{"codigo": "TUT-PSI-01", "nombre": "María Gómez", "area": "Psicología Educativa"}],
    "ADM": [{"codigo": "TUT-ADM-01", "nombre": "Andrés Castro", "area": "Gestión Empresarial"}],
}


def xml_response(xml: str, status: int = 200):
    return Response(xml, status=status, mimetype="application/xml")


@app.route("/")
def home():
    return jsonify({
        "sistema": "Sistemas externos simulados - CECAR",
        "formatos": {
            "sistema_academico": "XML",
            "sistema_tutorias": "JSON",
            "sistema_bienestar": "JSON",
            "sistema_gestion_estudiantil": "XML",
        },
    })


@app.route("/health")
def health():
    return jsonify({"ok": True, "servicio": "mock_systems"})


@app.route("/sistema-academico/estudiantes/<codigo>")
def sistema_academico_estudiante(codigo):
    estudiante = ESTUDIANTES.get(codigo)
    if not estudiante:
        xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<estudiante>
  <codigo>{codigo}</codigo>
  <estado>NO_ENCONTRADO</estado>
</estudiante>"""
        return xml_response(xml, 404)

    xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<estudiante>
  <codigo>{estudiante['codigo']}</codigo>
  <nombre>{estudiante['nombre']}</nombre>
  <programa>{estudiante['programa']}</programa>
  <estado>{estudiante['estado']}</estado>
</estudiante>"""
    return xml_response(xml)


@app.route("/sistema-tutorias/tutores")
def sistema_tutorias_tutores():
    programa = request.args.get("programa", "SIS").upper()
    return jsonify({
        "sistema": "Tutorías",
        "formato": "JSON",
        "programa": programa,
        "tutores_disponibles": TUTORES.get(programa, []),
    })


@app.route("/sistema-bienestar/alertas/<codigo>")
def sistema_bienestar_alertas(codigo):
    alerta = "SIN_ALERTAS"
    recomendacion = "Puede continuar con el proceso académico."
    if codigo.endswith("9"):
        alerta = "SEGUIMIENTO_BIENESTAR"
        recomendacion = "Remitir a Bienestar Universitario para acompañamiento."

    return jsonify({
        "sistema": "Bienestar Universitario",
        "formato": "JSON",
        "codigo_estudiante": codigo,
        "alerta": alerta,
        "recomendacion": recomendacion,
    })


@app.route("/sistema-gestion-estudiantil/programas/<codigo>")
def sistema_gestion_programa(codigo):
    codigo = codigo.upper()
    nombre = PROGRAMAS.get(codigo)
    if not nombre:
        xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<programa>
  <codigo>{codigo}</codigo>
  <estado>NO_ENCONTRADO</estado>
</programa>"""
        return xml_response(xml, 404)

    xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<programa>
  <codigo>{codigo}</codigo>
  <nombre>{nombre}</nombre>
  <estado>ACTIVO</estado>
</programa>"""
    return xml_response(xml)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
