"""
Urban Infrastructure Intelligence System
Main Flask Application Entry Point
"""
import os
import logging
from flask import Flask
from flask_cors import CORS
from flask_socketio import SocketIO
from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)

socketio = SocketIO()


def create_app(config_name: str = "development") -> Flask:
    app = Flask(__name__, template_folder="templates", static_folder="static")
    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "dev-secret")
    app.config["DEBUG"] = os.getenv("FLASK_DEBUG", "1") == "1"

    CORS(app, resources={r"/api/*": {"origins": "*"}})
    socketio.init_app(app, cors_allowed_origins="*", async_mode="threading")

    # Register blueprints
    from app.routes.dashboard import dashboard_bp
    from app.routes.vision import vision_bp
    from app.routes.graph import graph_bp
    from app.routes.rl import rl_bp
    from app.routes.rag import rag_bp
    from app.routes.agents import agents_bp
    from app.routes.simulation import simulation_bp
    from app.routes.reports import reports_bp

    app.register_blueprint(dashboard_bp)
    app.register_blueprint(vision_bp, url_prefix="/api/vision")
    app.register_blueprint(graph_bp, url_prefix="/api/graph")
    app.register_blueprint(rl_bp, url_prefix="/api/rl")
    app.register_blueprint(rag_bp, url_prefix="/api/rag")
    app.register_blueprint(agents_bp, url_prefix="/api/agents")
    app.register_blueprint(simulation_bp, url_prefix="/api/simulation")
    app.register_blueprint(reports_bp, url_prefix="/api/reports")

    logger.info("Urban AI System initialized successfully")
    return app


app = create_app()

if __name__ == "__main__":
    socketio.run(app, host="0.0.0.0", port=5000, debug=True, allow_unsafe_werkzeug=True)