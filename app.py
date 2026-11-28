
from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def inicio():
    return render_template("debate.html")


@app.route("/salud")
def salud():
    return {"estado": "activo", "proyecto": "BIA LINK Debate"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
