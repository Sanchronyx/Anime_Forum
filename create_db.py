import requests
import time
from models import db, Anime
from app import app

def fetch_and_store_anime(pages=100, delay=1):
    with app.app_context():
        for page in range(1, pages + 1):
            print(f"🔄 Fetching page {page}...")

            try:
                response = requests.get(f"https://api.jikan.moe/v4/anime?page={page}")
                response.raise_for_status()
                data = response.json()

                new_anime_count = 0
                for item in data.get("data", []):
                    mal_id = item["mal_id"]
                    if Anime.query.filter_by(mal_id=mal_id).first():
                        continue  # Skip if already exists

                    image_url = item["images"]["jpg"].get("image_url")
                    has_image = image_url is not None

                    anime = Anime(
                        mal_id=mal_id,
                        title=item["title"],
                        image_url=image_url,
                        synopsis=item.get("synopsis"),
                        score=item.get("score"),
                        episodes=item.get("episodes"),
                        status=item.get("status"),
                        year=item.get("year")
                    )

                    db.session.add(anime)
                    new_anime_count += 1

                db.session.commit()
                print(f"✅ Page {page} complete — {new_anime_count} new entries added.")
                time.sleep(delay)

            except requests.exceptions.RequestException as e:
                print(f"❌ Error fetching page {page}: {e}")
                break
            except Exception as db_error:
                print(f"❌ Database error: {db_error}")
                db.session.rollback()

if __name__ == "__main__":
    fetch_and_store_anime(pages=100, delay=1)
