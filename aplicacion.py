import os
from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.exc import OperationalError

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get("DATABASE_URL")
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

@app.route('/')
def home():
    return 'API de Reparaciones funcionando ✅'

@app.route('/ping-db')
def ping_db():
    try:
        db.session.execute('SELECT 1')
        return jsonify({"status": "ok", "message": "Conexión a la base de datos exitosa ✅"})
    except OperationalError as e:
        return jsonify({"status": "error", "message": str(e)}), 500

# No se necesita app.run() en producción

