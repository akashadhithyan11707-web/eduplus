from flask import Flask, render_template, session
from models import db
from blueprints.home import home_bp
from blueprints.auth import auth_bp
from blueprints.teacher import teacher_bp
from blueprints.student import student_bp
import os

def create_app():
    app = Flask(__name__)
    
    # Session configurations
    app.secret_key = 'educore_portal_secret_session_signing_key_2026'
    
    # SQLite Database configuration using absolute path
    base_dir = os.path.abspath(os.path.dirname(__file__))
    db_path = os.path.join(base_dir, 'instance', 'chatbot.db')
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{db_path}'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # Bind database
    db.init_app(app)

    # Register blueprints
    app.register_blueprint(home_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(teacher_bp, url_prefix='/teacher')
    app.register_blueprint(student_bp, url_prefix='/student')

    # Global Error Handlers
    @app.errorhandler(404)
    def page_not_found(e):
        return render_template('base.html', title="404 Not Found"), 404

    @app.errorhandler(500)
    def internal_server_error(e):
        return render_template('base.html', title="500 Server Error"), 500

    # Automatic database creation
    with app.app_context():
        db.create_all()

    return app

app = create_app()

if __name__ == '__main__':
    # Run server locally on port 5000
    app.run(debug=True, port=5000)
