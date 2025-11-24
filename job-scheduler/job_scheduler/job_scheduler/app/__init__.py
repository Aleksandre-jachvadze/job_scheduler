from flask import Flask
from .extensions import mongo
from .routes import main_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object("app.config.Config")
    mongo.init_app(app)
    app.register_blueprint(main_bp)
    return app
