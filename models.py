from werkzeug.security import check_password_hash
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from datetime import datetime
from flask_login import UserMixin

db = SQLAlchemy()
bcrypt = Bcrypt()

class User(db.Model, UserMixin):
    __tablename__ = 'user'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True)
    password_hash = db.Column(db.String(256), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    reviews = db.relationship('Review', back_populates='user')
    comments = db.relationship('Comment', back_populates='user')

    # Password helpers
    def set_password(self, password):
        self.password_hash = bcrypt.generate_password_hash(password).decode('utf-8')

    def check_password(self, password):
        if self.password_hash.startswith(("$2a$", "$2b$", "$2y$")):
            return bcrypt.check_password_hash(self.password_hash, password)
        return check_password_hash(self.password_hash, password)

class Anime(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    mal_id = db.Column(db.Integer, unique=True, nullable=False)
    title = db.Column(db.String(255), nullable=False)
    image_url = db.Column(db.String(500))
    synopsis = db.Column(db.Text)
    score = db.Column(db.Float)
    episodes = db.Column(db.Integer)
    status = db.Column(db.String(50))
    year = db.Column(db.Integer)
    has_image = db.Column(db.Boolean, default=True)
    
class Review(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    anime_id = db.Column(db.Integer, db.ForeignKey('anime.id'), nullable=False)
    rating = db.Column(db.Float, nullable=True)  # 1.0 to 10.0 scale
    text = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    user = db.relationship('User', back_populates='reviews')
    anime = db.relationship('Anime', backref='reviews')
    
class Comment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    anime_id = db.Column(db.Integer, db.ForeignKey('anime.id'), nullable=True)  # optional
    review_id = db.Column(db.Integer, db.ForeignKey('review.id'), nullable=True)  # optional
    text = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    user = db.relationship('User', back_populates='comments')
    anime = db.relationship('Anime', backref='comments', foreign_keys=[anime_id])
    review = db.relationship('Review', backref='comments', foreign_keys=[review_id])

    
class UserCollection(db.Model):
    __tablename__ = 'user_collection'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    anime_id = db.Column(db.Integer, db.ForeignKey('anime.id'), nullable=False)
    collection_name = db.Column(db.String(50), nullable=False)

    user = db.relationship('User', backref='collections')
    anime = db.relationship('Anime', backref='collections')

    
    

