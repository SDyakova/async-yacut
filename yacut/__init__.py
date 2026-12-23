import os

from flask import Flask
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URI')
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')
app.config['DISK_TOKEN'] = os.getenv('DISK_TOKEN')

db = SQLAlchemy(app)
migrate = Migrate(app, db)

from yacut import models  # noqa
from yacut import views  # noqa
from yacut import api_views  # noqa
from yacut import errorhandlers  # noqa
