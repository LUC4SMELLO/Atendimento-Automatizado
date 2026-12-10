from flask import Flask, redirect, url_for


from controllers.auth_routes import auth_bp
from controllers.painel_routes import painel_bp


app = Flask(__name__)
app.secret_key = "secret_key"


@app.route("/")
def index():
  return redirect(url_for("auth.login"))


app.register_blueprint(auth_bp)
app.register_blueprint(painel_bp)


if __name__ == "__main__":
    app.run(port=5000, debug=True, use_reloader=False)
