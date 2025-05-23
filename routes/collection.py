from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from models import db, Anime, UserCollection

collection_bp = Blueprint('collection', __name__)

# View a user's collection (e.g., favorites, watching)
@collection_bp.route('/collection/<string:name>')
@login_required
def show_collection(name):
    valid_collections = ['favorites', 'watching', 'completed', 'dropped', 'disliked']
    if name not in valid_collections:
        return "Invalid collection", 404

    entries = UserCollection.query.filter_by(user_id=current_user.id, collection_name=name).all()
    anime_list = [Anime.query.get(entry.anime_id) for entry in entries]

    return render_template('collection.html', name=name.capitalize(), anime_list=anime_list)

# Add anime to a collection
@collection_bp.route('/collection/add/<int:anime_id>', methods=['POST'])
@login_required
def add(anime_id):
    collection_name = request.form.get('collection_name')

    if not collection_name:
        flash("Please choose a collection.")
        return redirect(url_for('anime.anime_id', anime_id=anime_id))

    existing = UserCollection.query.filter_by(
        user_id=current_user.id,
        anime_id=anime_id,
        collection_name=collection_name
    ).first()

    if existing:
        flash("Anime already exists in this collection.")
    else:
        new_entry = UserCollection(
            user_id=current_user.id,
            anime_id=anime_id,
            collection_name=collection_name
        )
        db.session.add(new_entry)
        db.session.commit()
        flash("Anime added to your collection!")

    return redirect(url_for('anime.anime_id', anime_id=anime_id))

# Remove anime from a collection
@collection_bp.route('/collection/remove/<int:anime_id>/<string:collection_name>', methods=['POST'])
@login_required
def remove(anime_id, collection_name):
    entry = UserCollection.query.filter_by(
        user_id=current_user.id,
        anime_id=anime_id,
        collection_name=collection_name
    ).first()

    if entry:
        db.session.delete(entry)
        db.session.commit()
        flash("Anime removed from your collection.")
    else:
        flash("Anime not found in this collection.")

    return redirect(url_for('collection.show_collection', name=collection_name))
