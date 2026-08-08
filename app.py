from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from database import db
from routes.routers import aluno_bp, professor_bp, rotas_bp

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///escola.db"
app.config["SECRET_KEY"] = 'minhachavesupersecretaqueninguemvaidescobrir'

db.init_app(app)

app.register_blueprint(rotas_bp, url_prefix='/')
app.register_blueprint(aluno_bp)
app.register_blueprint(professor_bp)


with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)