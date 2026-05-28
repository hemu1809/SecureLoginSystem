from flask import Flask, request, redirect, session
from flask_bcrypt import Bcrypt

app = Flask(__name__)
app.secret_key = "1234"
bcrypt = Bcrypt(app)

users = {}

@app.route("/")
def home():
    if "user" in session:
        return f"Hello {session['user']} <br><a href='/logout'>Logout</a>"
    return "<a href='/login'>Login</a> | <a href='/register'>Register</a>"

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        u = request.form["username"]
        p = request.form["password"]

        users[u] = bcrypt.generate_password_hash(p).decode("utf-8")
        return "Registered! <a href='/login'>Login</a>"

    return '''
    <h2>Register</h2>
    <form method="post">
    Username: <input name="username"><br>
    Password: <input name="password"><br>
    <button>Register</button>
    </form>
    '''

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        u = request.form["username"]
        p = request.form["password"]

        if u in users and bcrypt.check_password_hash(users[u], p):
            session["user"] = u
            return redirect("/")
        return "Wrong login"

    return '''
    <h2>Login</h2>
    <form method="post">
    Username: <input name="username"><br>
    Password: <input name="password"><br>
    <button>Login</button>
    </form>
    '''

@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/")

app.run(debug=True)