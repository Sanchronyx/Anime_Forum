# Anime Forum · Flask edition

My original anime catalog and review site for 系統分析與設計. It uses Flask, Jinja templates and SQLAlchemy. Registered users can rate shows and organize them into collections.

## Run locally

Use a fresh Python 3.12 environment in the repository root.

```sh
python -m pip install -r requirements.txt
python -m flask --app app run
```

Open http://127.0.0.1:5000 and register an account. The app creates its SQLite tables on startup. The catalog starts empty. Run `python create_db.py` in a second terminal to import anime from Jikan over the network.

Copy `.env.example` to `.env` if you want to configure a database URL or a stable `FLASK_KEY`. Keep that file private. The default session key changes on restart.

The [React and TypeScript edition](https://github.com/Sanchronyx/AnimeForumTsx) adds discussion boards, notifications and admin tools.
