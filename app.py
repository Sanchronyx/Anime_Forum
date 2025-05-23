from flask import Flask, render_template, request, redirect, flash, session, url_for
from flask_login import LoginManager, login_user, logout_user, login_required
from config import SQLALCHEMY_DATABASE_URI, SECRET_KEY
from models import db, bcrypt, User, Anime
from routes.register import register_bp
from routes.auth import auth_bp
from routes.anime import anime_bp
from routes.collection import collection_bp
from routes.anime import anime_bp

app = Flask(__name__)
app.secret_key = SECRET_KEY
app.config['SQLALCHEMY_DATABASE_URI'] = SQLALCHEMY_DATABASE_URI
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = SECRET_KEY

db.init_app(app)
bcrypt.init_app(app)
app.register_blueprint(register_bp)
app.register_blueprint(auth_bp)
app.register_blueprint(anime_bp)
app.register_blueprint(collection_bp)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@app.before_request
def create_tables():
    db.create_all()

@app.route("/")
def home():
    return render_template("home.html")

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@app.route('/profile')
@login_required
def profile():
    return render_template('profile.html')

@app.route('/search')
def search():
    query = request.args.get('q', '')
    # Do a search query on your anime DB
    return render_template('search_results.html', query=query)

if __name__ == "__main__":
    app.run(debug=True)
