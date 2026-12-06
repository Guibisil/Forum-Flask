from flask import Flask
from flask_migrate import Migrate
from models import db
import jinja2
from routes.get import get_bp
from routes.post import post_bp
from models import db, Usuario
import bcrypt

app = Flask(__name__) 
app.jinja_env.undefined = jinja2.StrictUndefined

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///banco_dados.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'chave_flash'

db.init_app(app)
migrate = Migrate(app, db)

app.register_blueprint(get_bp)
app.register_blueprint(post_bp)


if __name__ == "__main__":
    with app.app_context():
        db.create_all()

        admin_existente = Usuario.query.filter_by(nome='admin').first()
        if not admin_existente:
            senha_hash = bcrypt.hashpw('123'.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
            
            novo_admin = Usuario(
                nome='admin',
                email='admin@email.com',
                senha=senha_hash,
                admin=True
            )
            db.session.add(novo_admin)
            db.session.commit()

    app.run(debug=True)
