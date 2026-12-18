from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from what_to_watch.settings import Config
from flask_migrate import Migrate

app = Flask(__name__)
app.config.from_object(Config)
db = SQLAlchemy(app)
migrate = Migrate(app, db)

from . import cli_commands
from .models import Opinion
from .views import *
from .error_handlers import *
from .forms import *
