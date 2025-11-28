from flask import Flask

app = Flask(__name__)
@app.route("/")
def index():
    return "Index Page"
@app.route("/login")
def login():
    return "Login Page"
@app.route("/register")
def register():
    return "Register Page"

if __name__  == "__main__":
    app.run()