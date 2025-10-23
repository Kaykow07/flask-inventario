import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from dotenv import load_dotenv

# Carga las variables de entorno
load_dotenv()

# Inicializa extensiones (sinlazadas a la app después)
db = SQLAlchemy()
login_manager = LoginManager()
login_manager.login_view = 'autenticacion.login'
login_manager.login_message_category = 'info'

from aplicacion.modelos import Usuario

@login_manager.user_loader
def load_user(user_id):
    """
    Función de callback requerida por Flask-Login.
    Carga un usuario a partir de su ID almacenado en la sesión.
    """
    # Usamos int(user_id) porque el ID viene de la sesión como una cadena
    return Usuario.query.get(int(user_id))


def create_app():
    # Eliminamos la lógica de la ruta manual (ROOT_DIR, os.path.join, etc.)
    # Flask ahora buscará 'templates/' en la misma carpeta que app.py
    app = Flask(__name__)
    
    # --- Configuración ---
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'una_clave_secreta_por_defecto_y_mala')
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///inventario.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # --- Inicialización de Extensiones ---
    db.init_app(app)
    login_manager.init_app(app)

    # Importa y conecta los modelos (la importación aún debe ser relativa al paquete 'aplicacion')
    from aplicacion import modelos 
    
    # --- Registro de Blueprints ---
    
    # 1. Blueprint para Autenticación
    from aplicacion.autenticacion.rutas import autenticacion
    app.register_blueprint(autenticacion, url_prefix='/')

    # 2. Blueprint para Inventario
    from aplicacion.inventario.rutas import inventario
    app.register_blueprint(inventario, url_prefix='/inventario')
    
    return app

if __name__ == '__main__':
    # Esto ya no es necesario si usas flask run
    # app = crear_app()
    # app.run(debug=True) 
    pass