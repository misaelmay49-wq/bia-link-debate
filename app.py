
from flask import Flask, render_template, request
from flask_babel import Babel, get_locale as babel_get_locale

app = Flask(__name__)

IDIOMAS = ["es", "en"]

MONEDAS_POR_REGION = {
    "MX": "MXN",
    "US": "USD",
    "GB": "GBP",
    "CA": "CAD",
    "AU": "AUD",
}

app.config["BABEL_DEFAULT_LOCALE"] = "es"
app.config["BABEL_DEFAULT_TIMEZONE"] = "America/Mexico_City"


def seleccionar_idioma():
    return request.accept_languages.best_match(IDIOMAS) or "es"


babel = Babel(app, locale_selector=seleccionar_idioma)


def idioma_actual():
    idioma = babel_get_locale()
    return str(idioma) if idioma else "es"



def moneda_actual():
    MONEDAS_POR_REGION = {
        "MX": "MXN",
        "US": "USD",
        "GB": "GBP",
        "CA": "CAD",
        "AU": "AUD",
    }

    for idioma, calidad in request.accept_languages:
        partes = idioma.replace("_", "-").split("-")

        for parte in partes[1:]:
            region = parte.upper()

            if region in MONEDAS_POR_REGION:
                return MONEDAS_POR_REGION[region]

    return "MXN"


app.jinja_env.globals["get_locale"] = idioma_actual
app.jinja_env.globals["get_currency"] = moneda_actual


@app.route("/")
def inicio():
    return render_template("debate.html")


@app.route("/salud")
def salud():
    return {
        "estado": "activo",
        "proyecto": "BIA LINK Debate"
    }


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )
