from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from models import db, Anime, Review

anime_bp = Blueprint('anime', __name__)

@anime_bp.route('/anime/<int:anime_id>', methods=['GET', 'POST'])
def anime_detail(anime_id):
    anime = Anime.query.get_or_404(anime_id)
    return render_template('anime_detail.html', anime=anime)

# Optional: add this if user reviews are submitted here instead of in a separate blueprint
@anime_bp.route('/anime/<int:anime_id>/review', methods=['POST'])
@login_required
def submit_review(anime_id):
    text = request.form.get('text')
    rating = request.form.get('rating')
    if text and rating:
        review = Review(
            user_id=current_user.id,
            anime_id=anime_id,
            text=text,
            rating=float(rating)
        )
        db.session.add(review)
        db.session.commit()
        flash('Review submitted!')
    else:
        flash('Both review text and rating are required.')
    return redirect(url_for('anime.anime_detail', anime_id=anime_id))
