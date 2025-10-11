import os
from flask import Flask
from dotenv import load_dotenv
load_dotenv()

def create_app():
    base = os.path.dirname(os.path.dirname(__file__))
    template_dir = os.path.join(base, 'app', 'templates')
    static_dir = os.path.join(base, 'app', 'static')
    app = Flask(__name__, template_folder=template_dir, static_folder=static_dir)
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-change-me')
    from .routes import bp
    app.register_blueprint(bp)
    return app
