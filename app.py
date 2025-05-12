from flask import Flask, render_template
import secrets
import config

app = Flask(__name__)
app.secret_key = config.FLASK_KEY

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/register")
def register():
    return render_template("register.html")

@app.route("/login")
def login():
    return render_template("login.html")

if __name__ == "__main__":
    app.run(debug = True)
    
    