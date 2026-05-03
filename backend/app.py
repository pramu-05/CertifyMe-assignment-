from flask import Flask
from flask_cors import CORS
from database import db

from routes.auth import auth
from routes.opportunity import opportunity

app = Flask(__name__)
CORS(app)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///data.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

app.register_blueprint(auth, url_prefix='/api')
app.register_blueprint(opportunity, url_prefix='/api')

with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True)