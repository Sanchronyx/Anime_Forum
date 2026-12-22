from flask import Flask, render_template, request, redirect, flash, session, url_for
from flask_login import LoginManager, login_user, logout_user, login_required
from config import SQLALCHEMY_DATABASE_URI, SECRET_KEY
from models import db, bcrypt, User, Anime, Review
from routes.register import register_bp
from routes.auth import auth_bp
from routes.anime import anime_bp
from routes.collection import collection_bp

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
login_manager.login_view = 'auth.login'

with app.app_context():
    db.create_all()

@app.route("/")
def home():
    return render_template("home.html", top_anime=Anime.query.order_by(Anime.score.desc()).limit(10).all(),
                           recent_reviews=Review.query.order_by(Review.created_at.desc()).limit(6).all())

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
    results = Anime.query.filter(Anime.title.icontains(query.strip(), autoescape=True)).order_by(Anime.title)
    page = results.paginate(per_page=24, error_out=False)
    return render_template("anime_list.html", anime=page.items, pagination=page, query=query)

if __name__ == "__main__":
    app.run(debug=True)
