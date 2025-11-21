from flask import Flask

def create_app():
    app = Flask(__name__)
    
    # Configuración
    app.config.from_object('app.config.Config')
    
    # Registrar blueprint de tasas
    from app.controllers.exchange_controller import exchange_bp
    app.register_blueprint(exchange_bp)
    
    return app