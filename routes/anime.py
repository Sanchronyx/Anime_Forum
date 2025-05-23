from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from models import db, Anime, Review

anime_bp = Blueprint("anime", __name__)

@anime_bp.route('/anime/<int:anime_id>')
def anime_id(anime_id):
    anime = Anime.query.get_or_404(anime_id)
    return render_template("anime_id.html", anime=anime)

@anime_bp.route("/anime")
@login_required
def anime_list():
    page = request.args.get("page", 1, type=int)
    per_page = 24  

    pagination = Anime.query.order_by(Anime.title).paginate(page=page, per_page=per_page)
    return render_template("anime_list.html", anime=pagination.items, pagination=pagination)

@anime_bp.route('/anime/<int:anime_id>/review', methods=['POST'])
@login_required
def submit_review(anime_id):
    text = request.form.get('text')
    rating = request.form.get('rating')

    if not text or not rating:
        flash('Both review and rating are required.')
        return redirect(url_for('anime.anime_id', anime_id=anime_id))

    review = Review(
        user_id=current_user.id,
        anime_id=anime_id,
        text=text,
        rating=float(rating)
    )

    db.session.add(review)
    db.session.commit()
    flash('Review submitted!')

    return redirect(url_for('anime.anime_id', anime_id=anime_id))