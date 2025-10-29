"""
Examen Unidad III 
Autor: Maria Adalid Bahena Praxedis
Fecha: Miércoles 29 Octubre 2025

Descripción:
Objetivo del examen
Desarrollar una API básica con Flask que permita:

Crear un diccionario de dispositivos de red.
Agregar nuevos dispositivos.
Modificar dispositivos existentes.
Mostrar un listado de todos los dispositivos en formato HTML, 
donde cada dispositivo se muestre en un <div> con nombre, 
descripción y características

Requisitos técnicos

Usar Flask.
Usar un diccionario como estructura principal de almacenamiento.
Implementar al menos tres rutas:

GET /dispositivos_html: muestra todos los dispositivos en HTML.
POST /dispositivos: agrega un nuevo dispositivo.
PUT /dispositivos/<id>: modifica un dispositivo existente.

Ejemplo del Diccionario de dispositivos: 
{
  "id": "router01",
  "nombre": "Router Principal",
  "descripcion": "Router de borde para salida a Internet",
  "ip": "192.168.1.1",
  "mac": "00:1A:2B:3C:4D:5E",
  "ubicacion": "Sala de servidores",
  "tipo": "Router",
  "otros": ""
}

Recuerda tener al menos 3 commits en tu repositorio. 

Para puntos extra
Puedes ocupar css para añadir puntos a tu examen, perzonalizalo con estilos como el siguiente:
<style>
    .dispositivo {
        border: 1px solid #ccc;
        padding: 10px;
        margin: 10px;
    }
</style>

Puntos extra para añador formula en el campo de otros
la formula es la siguente: 

último octeto de la IP * 3 + longitud del nombre del dispositivo + ":" + nombre (Cambiando los espacios por _)

"""

from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

# Diccionario de dispositivos
dispositivos = {}

# Mostrar los dispositivos
@app.route('/dispositivos_html', methods=['GET'])
def mostrar_dispositivos_html():
    html = """
    <html>
    <head>
        <title>Listado de Dispositivos</title>
        <style>
            .dispositivo {
                color-font: orange;
                font-family: Arial;
                background: yellow;
                border: 5px solid #000000;
                padding: 10px;
                margin: 10px;
            }
        </style>
    </head>
    <body>
        <h1>Dispositivos de Red</h1>
        {% for d in dispositivos.values() %}
        <div class="dispositivo">
            <h2>{{ d.nombre }}</h2>
            <p><b>Descripción:</b> {{ d.descripcion }}</p>
            <p><b>IP:</b> {{ d.ip }}</p>
            <p><b>MAC:</b> {{ d.mac }}</p>
            <p><b>Ubicación:</b> {{ d.ubicacion }}</p>
            <p><b>Tipo:</b> {{ d.tipo }}</p>
            <p><b>Otros:</b> {{ d.otros }}</p>
        </div>
        {% endfor %}
    </body>
    </html>
    """
    return render_template_string(html, dispositivos=dispositivos)

# Agregar un nuevo dispositivo
@app.route('/dispositivos', methods=['POST'])
def agregar_dispositivo():
    data = request.get_json()
    if not data or "id" not in data:
        return jsonify({"error": "Faltan datos o ID"}), 400

    dispositivos[data["id"]] = data
    return jsonify({"mensaje": "Dispositivo agregado", "dispositivo": data}), 201

# Modificar un dispositivo existente
@app.route('/dispositivos/<id>', methods=['PUT'])
def modificar_dispositivo(id):
    if id not in dispositivos:
        return jsonify({"error": "Dispositivo no encontrado"}), 404

    data = request.get_json()
    for clave, valor in data.items():
        dispositivos[id][clave] = valor

    return jsonify({"mensaje": "Dispositivo modificado", "dispositivo": dispositivos[id]}), 200

# Ruta de prueba
@app.route('/', methods=['GET'])
def test():
    return "API funcionando correctamente"

if __name__ == '__main__':
    app.run(debug=True)