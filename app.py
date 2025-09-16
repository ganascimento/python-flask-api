from flask import Flask
from flask_cors import CORS
from dotenv import load_dotenv
import os
from routes.user_routes import user_bp
from routes.auth_routes import auth_bp
from routes.article_routes import article_bp
from routes.task_routes import task_bp
from flasgger import Swagger
from utils.swagger_config import swagger_template
from db import db
from flask_migrate import Migrate
import utils.models_imports

load_dotenv()

app = Flask(__name__)
Swagger(app,template=swagger_template)
CORS(app)

app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('SQLALCHEMY_DATABASE_URI')
db.init_app(app)
migrate = Migrate(app, db)

app.register_blueprint(user_bp)
app.register_blueprint(auth_bp)
app.register_blueprint(article_bp)
app.register_blueprint(task_bp)

if __name__ == '__main__':
    app.run(debug=True)
