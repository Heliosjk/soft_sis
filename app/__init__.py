import os
from flask import Flask, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from dotenv import load_dotenv
from datetime import datetime

# Inicialización de extensiones
db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()

# Cargar variables de entorno
load_dotenv()

def create_app():
    app = Flask(__name__)

    # Configuración
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('SQLALCHEMY_DATABASE_URI')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # Inicializar extensiones con la app
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    
    # Configurar la vista de login (para redirigir si no hay sesión)
    login_manager.login_view = 'auth.login'

    app.jinja_env.globals.update(now=datetime.utcnow)

    # --- IMPORTAR Y REGISTRAR BLUEPRINTS ---
    # Esto conecta tus rutas (login, servicios, reservas) con la app principal
    from .routes.auth import auth_bp
    from .routes.servicios import servicios_bp
    from .routes.reservas import reservas_bp
    from .routes.admin import admin_bp
    from .routes.payments import payments_bp
    from .routes.api import api_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(servicios_bp)
    app.register_blueprint(reservas_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(payments_bp)
    app.register_blueprint(api_bp)

    # --- RUTA PRINCIPAL (Soluciona el Error 404) ---
    @app.route('/')
    def index():
        # Redirige automáticamente al Login al entrar a la página
        return redirect(url_for('auth.login'))

    return app

